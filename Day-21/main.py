"""
main.py  -  app set-up: lifespan (shared resources), middleware, error format, unversioned routes.

  /v1/...  synchronous (original)      routes_v1.py
  /v2/...  asynchronous                routes_v2.py
  /health, /documents                  here (shared by both versions)

The real work lives in pipeline.py (shared steps), rag_core.py (RAG logic), validation.py (file checks).
Run with ONE worker: the job registry lives in this process's memory.
"""
import logging
import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv

load_dotenv()

from fastapi import Depends, FastAPI, HTTPException, Request  # noqa: E402
from fastapi.exceptions import RequestValidationError  # noqa: E402
from fastapi.responses import JSONResponse  # noqa: E402
from starlette.exceptions import HTTPException as StarletteHTTPException  # noqa: E402

import rag_core  # noqa: E402
import routes_v1  # noqa: E402
import routes_v2  # noqa: E402
from dependencies import AskLimiter, Settings, get_col, get_jobs  # noqa: E402
from jobs import JobRegistry  # noqa: E402
from middleware import RequestContextMiddleware  # noqa: E402
from schemas import DeleteResponse, DocumentsResponse, ErrorResponse, HealthResponse  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger("rag.app")

CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_store")


@asynccontextmanager
async def lifespan(app):
    app.state.col = rag_core.open_collection(CHROMA_PATH)        # fails clearly if the store cannot open
    app.state.jobs = JobRegistry()
    settings = Settings.from_env()
    app.state.limiter = AskLimiter(settings.max_concurrent_ask, settings.queue_timeout_s)
    removed = rag_core.remove_partial_documents(app.state.col)   # no job can be running yet: these are leftovers
    if removed:
        logger.warning("Removed %d half-indexed document(s) left by a previous run: %s", len(removed), removed)
    rag_core.get_embedder()                                      # load MiniLM once, at startup
    yield
    await rag_core.close_llm_clients()                           # close Groq connections cleanly


DESCRIPTION = """
Upload a PDF or TXT file, then ask questions about it. Answers come with their sources.

* **V1** (`/v1/...`) is the original synchronous API.
* **V2** (`/v2/...`) is the asynchronous API. `/v2/upload` replies *accepted* and indexes in the background;
  check `/v2/jobs/{job_id}`.
* Every response carries `X-Request-ID` and `X-Process-Time-ms` headers. Errors use one shape:
  `{"detail": "...", "request_id": "..."}` (422 adds an `errors` list).
"""

app = FastAPI(title="RAG API (Day 21)", version="2.0", description=DESCRIPTION, lifespan=lifespan)
app.add_middleware(RequestContextMiddleware)
app.include_router(routes_v1.router)
app.include_router(routes_v2.router)


# ---------------- one error shape for everything ----------------
@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return JSONResponse(status_code=exc.status_code, headers=getattr(exc, "headers", None),
                        content={"detail": exc.detail, "request_id": getattr(request.state, "request_id", None)})


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    errors = [{"field": ".".join(str(p) for p in e["loc"] if p != "body"), "message": e["msg"]}
              for e in exc.errors()]
    return JSONResponse(status_code=422, content={"detail": "Invalid request.", "errors": errors,
                                                  "request_id": getattr(request.state, "request_id", None)})


# ---------------- shared, unversioned endpoints ----------------
ERRORS = {code: {"model": ErrorResponse} for code in (404, 409)}


@app.get("/health", response_model=HealthResponse, tags=["Shared"])
def health(col=Depends(get_col)):
    return {"status": "ok", "indexed_chunks": col.count()}


@app.get("/documents", response_model=DocumentsResponse, tags=["Shared"])
def list_documents(col=Depends(get_col), jobs: JobRegistry = Depends(get_jobs)):
    """Finished documents only: a document still being indexed is not listed."""
    hidden = jobs.active_doc_ids()
    docs = {}
    for m in col.get(include=["metadatas"])["metadatas"]:
        if m["doc_id"] in hidden:
            continue
        d = docs.setdefault(m["doc_id"], {"doc_id": m["doc_id"], "filename": m["filename"],
                                          "file_type": m["file_type"], "uploaded_at": m["uploaded_at"],
                                          "chunks": 0})
        d["chunks"] += 1
    return {"count": len(docs), "documents": list(docs.values())}


@app.delete("/documents/{doc_id}", response_model=DeleteResponse, responses=ERRORS, tags=["Shared"])
def delete_document(doc_id: str, col=Depends(get_col), jobs: JobRegistry = Depends(get_jobs)):
    # claim the document first: while this delete runs, no upload of the same document can start,
    # and while an upload is indexing, this claim fails (409).
    job, created = jobs.claim(doc_id, doc_id, "delete")
    if not created:
        raise HTTPException(409, "That document is being indexed or deleted right now. Try again when it has finished.")
    try:
        if not col.get(where={"doc_id": doc_id}, limit=1)["ids"]:
            raise HTTPException(404, "Document not found.")
        col.delete(where={"doc_id": doc_id})
    finally:
        jobs.finish(job["job_id"])
    return {"message": "Deleted.", "doc_id": doc_id}
