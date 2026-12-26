"""
main.py  -  the web layer (FastAPI endpoints).  The real work lives in:
    validation.py  (is this file safe and readable?)
    rag_core.py    (your Day 16 RAG logic)

The endpoints are plain `def`, not `async def`: FastAPI then runs each one in a worker
thread, so a slow upload does not freeze /health or /ask.
"""
import hashlib
import os
import time
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, File, HTTPException, Request, UploadFile  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

import rag_core  # noqa: E402
import validation as V  # noqa: E402

CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_store")


@asynccontextmanager
async def lifespan(app):
    app.state.col = rag_core.open_collection(CHROMA_PATH)   # fails clearly if the store cannot open
    rag_core.get_embedder()                                  # load MiniLM once, at startup
    yield


app = FastAPI(title="RAG API (Day 17)", version="1.0", lifespan=lifespan)


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000)
    doc_id: Optional[str] = None            # optional: ask one document only
    top_k: int = Field(rag_core.TOP_K, ge=1, le=10)
    include_continuation: bool = False      # Day 23: add the text that follows each chunk
    retrieve_only: bool = False             # Day 23: return the chunks without asking the LLM


@app.get("/health")
def health(request: Request):
    return {"status": "ok", "indexed_chunks": request.app.state.col.count()}


@app.post("/upload")
def upload(request: Request, file: UploadFile = File(...)):
    col = request.app.state.col

    # 1-3: cheap checks first
    file_type = V.file_type_from_name(file.filename)
    data = V.read_bounded(file)
    if file_type == "pdf":
        V.check_pdf_header(data)
        text = None
    else:
        text = V.decode_txt(data)

    # 4: duplicate check. Same bytes -> same hash -> same doc_id.
    file_hash = hashlib.sha256(data).hexdigest()
    doc_id = file_hash[:12]
    status = rag_core.doc_status(col, doc_id)
    if status == "complete":
        return {"message": "Duplicate file, already indexed.", "doc_id": doc_id,
                "filename": file.filename, "duplicate": True}
    if status == "partial":
        col.delete(where={"doc_id": doc_id})     # leftovers of an interrupted earlier upload

    # 5-7: parse and extract text
    pages_failed, pages_empty, n_pages = [], [], None
    pieces = []                                   # list of (page_or_None, cleaned_text)
    if file_type == "pdf":
        reader = V.open_pdf(data)
        n_pages = len(reader.pages)
        page_text, pages_failed, pages_empty = V.extract_pdf_pages(reader)
        for page_no, raw in page_text.items():
            pieces.append((page_no, rag_core.clean_text(raw)))
    else:
        pieces.append((None, rag_core.clean_text(text)))
    if not any(t for _, t in pieces):
        raise HTTPException(422, "No extractable text found (scanned or image-only PDF, or a blank text file).")

    # 8-9: chunk (Day 16 chunker; chunks never cross a PDF page) and attach metadata
    uploaded_at = datetime.now(timezone.utc).isoformat()
    ids, docs, metas = [], [], []
    for page_no, page_clean in pieces:
        for chunk in rag_core.chunk_text(page_clean, rag_core.CHUNK_SIZE, rag_core.OVERLAP_RATIO):
            meta = {"doc_id": doc_id, "filename": file.filename, "file_type": file_type,
                    "chunk_index": len(ids), "file_hash": file_hash, "uploaded_at": uploaded_at}
            if page_no is not None:
                meta["page"] = page_no
            ids.append(f"{doc_id}-{len(ids)}")
            docs.append(chunk)
            metas.append(meta)
    for m in metas:
        m["chunk_total"] = len(ids)

    # 10: embed + store in batches, with rollback
    try:
        rag_core.add_chunks(col, ids, docs, metas)
    except Exception:
        raise HTTPException(500, "Indexing failed. Nothing from this upload was kept.")

    out = {"message": "Uploaded and indexed.", "doc_id": doc_id, "filename": file.filename,
           "file_type": file_type, "chunks": len(ids), "duplicate": False}
    if file_type == "pdf":
        out.update({"pages": n_pages, "pages_failed": pages_failed, "pages_without_text": pages_empty})
        if pages_failed or pages_empty:
            out["message"] = "Indexed with warnings: some pages could not be read or had no text."
    return out


@app.get("/documents")
def list_documents(request: Request):
    metas = request.app.state.col.get(include=["metadatas"])["metadatas"]
    docs = {}
    for m in metas:
        d = docs.setdefault(m["doc_id"], {"doc_id": m["doc_id"], "filename": m["filename"],
                                          "file_type": m["file_type"], "uploaded_at": m["uploaded_at"],
                                          "chunks": 0})
        d["chunks"] += 1
    return {"count": len(docs), "documents": list(docs.values())}


@app.delete("/documents/{doc_id}")
def delete_document(doc_id: str, request: Request):
    col = request.app.state.col
    if not col.get(where={"doc_id": doc_id}, limit=1)["ids"]:
        raise HTTPException(404, "Document not found.")
    col.delete(where={"doc_id": doc_id})
    return {"message": "Deleted.", "doc_id": doc_id}


@app.post("/ask")
def ask(req: AskRequest, request: Request):
    question = req.question.strip()
    if not question:
        raise HTTPException(422, "Question cannot be blank.")
    col = request.app.state.col
    if col.count() == 0:
        raise HTTPException(404, "No documents uploaded yet. Upload a PDF or TXT file first.")

    t0 = time.time()
    docs, metas, dists = rag_core.retrieve(col, question, req.top_k, req.doc_id)
    if not docs:
        raise HTTPException(404, "No indexed document found for that doc_id.")

    sources = []
    for text, m, dist in zip(docs, metas, dists):
        s = {"doc_id": m["doc_id"], "filename": m["filename"], "file_type": m["file_type"],
             "chunk_index": m["chunk_index"], "distance": round(dist, 3), "text": text}
        if "page" in m:
            s["page"] = m["page"]
        if req.include_continuation:
            s["continuation"] = rag_core.get_continuation(col, text, m)
        sources.append(s)

    # relevance check: cosine distance, lower = closer. Only active once a threshold is set.
    threshold = rag_core.get_threshold()
    if threshold is not None and dists[0] > threshold:
        return {"question": question, "answer": "I don't know. The document does not seem to contain "
                "relevant information for this question.", "abstained": True,
                "threshold": threshold, "sources": sources, "latency_s": round(time.time() - t0, 2)}

    if req.retrieve_only:      # Day 23: the caller only wants the chunks, so skip the LLM request
        return {"question": question, "answer": "", "abstained": False, "retrieve_only": True,
                "threshold": threshold, "sources": sources, "latency_s": round(time.time() - t0, 2)}

    try:
        answer = rag_core.ask_llm(question, docs)
    except rag_core.LLMError as e:
        raise HTTPException(e.status, e.message)

    return {"question": question, "answer": answer, "abstained": False,
            "threshold": threshold, "sources": sources, "latency_s": round(time.time() - t0, 2)}
