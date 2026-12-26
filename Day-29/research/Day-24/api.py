"""Thin FastAPI layer around Day-23's multi-agent workflow.

Run (from the Day-24 folder):  uvicorn api:app --port 8001      (the RAG API keeps port 8000)
Docs: http://localhost:8001/docs
Endpoints:  GET /health   POST /research
Day-23's agents and graph are imported from the sibling Day-23 folder; nothing is copied or changed.
"""
import logging
import threading
import time
import uuid
from collections import Counter
from pathlib import Path

import config  # noqa: F401  (must come first: it links Day-23 and loads the Day-24 .env)
from config import ConfigError, config_summary, require_keys
from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from logging_config import redact, setup_logging
from observability import log_run, wrap_agents
from pydantic import BaseModel, ConfigDict, Field
import requests

from analyzer_agent import analyze                      # Day-23
from communication_log import run_and_record            # Day-23
from coordinator_agent import plan_research             # Day-23
from critic_agent import critique                       # Day-23
from research_agent import research                     # Day-23
from research_graph import build_graph                  # Day-23
from writer_agent import write_report                   # Day-23

setup_logging()
logger = logging.getLogger("research.api")

VERSION = "1.0.0"
STARTED = time.time()
METRICS: Counter = Counter()  # simple in-memory counters, shown by /health
# run_and_record() redirects stdout for the whole process, so only one research run at a time.
RUN_LOCK = threading.Lock()

app = FastAPI(title="Multi-Agent Research Assistant", version=VERSION)


class ResearchRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=3, max_length=1000, description="The research question")


class ResearchResponse(BaseModel):
    question: str
    status: str  # approved | needs_manual_review | insufficient_evidence
    revision_count: int
    report: str
    errors: list[str]
    trace: list[str]


LOCAL = threading.local()
JOBS: dict = {}  # web-page runs, kept in memory only


def tracked(name, agent, events):
    """Record when each real agent starts and ends, so the page shows true progress."""
    def wrapper(*args, **kwargs):
        events.append({"agent": name, "state": "running"})
        try:
            result = agent(*args, **kwargs)
        except Exception:
            events.append({"agent": name, "state": "failed"})
            raise
        failed = isinstance(result, dict) and result.get("status") == "failed"
        events.append({"agent": name, "state": "failed" if failed else "done"})
        return result
    return wrapper


def real_runner(question: str) -> dict:
    """Runs Day-23's real five-agent graph, with logging wrapped around each agent."""
    require_keys()
    agents = wrap_agents({
        "planner": plan_research, "research": research, "analyzer": analyze,
        "critic": critique, "writer": write_report,
    })
    events = getattr(LOCAL, "events", None)     # set only for web-page jobs
    if events is not None:
        agents = {name: tracked(name, fn, events) for name, fn in agents.items()}
    graph = build_graph(agents)
    with RUN_LOCK:
        final, steps = run_and_record(graph, question)
    log_run(final, steps)
    return final


def get_runner():
    """A dependency, so tests can swap in a fake workflow."""
    return real_runner


@app.get("/health")
def health() -> dict:
    summary = config_summary()
    return {
        "status": "ok" if summary["groq_api_key_set"] else "degraded",
        "version": VERSION,
        "uptime_seconds": round(time.time() - STARTED, 1),
        "config": summary,
        "metrics": dict(METRICS),
    }



def rag_request(method: str, path: str, *, files=None) -> dict:
    """Call the Day-17 RAG service and translate its response into this API."""
    rag_url = config_summary()["rag_url"].rstrip("/")
    try:
        response = requests.request(method, f"{rag_url}{path}", files=files, timeout=180)
    except requests.RequestException as error:
        logger.warning("RAG service request failed: %s", type(error).__name__)
        raise HTTPException(502, "The RAG service is unavailable. Check that the Day-17 API is running.")

    try:
        payload = response.json()
    except ValueError:
        payload = {"detail": "The RAG service returned an invalid response."}
    if not response.ok:
        detail = payload.get("detail", "The RAG service rejected the request.") if isinstance(payload, dict) else "The RAG service rejected the request."
        raise HTTPException(response.status_code, detail)
    return payload


@app.get("/documents")
def documents_list() -> dict:
    """List documents indexed by the Day-17 RAG service."""
    return rag_request("GET", "/documents")


@app.post("/documents")
def upload_document(file: UploadFile = File(...)) -> dict:
    """Forward a PDF/TXT upload to the existing Day-17 validation and indexing pipeline."""
    if not file.filename:
        raise HTTPException(400, "Choose a PDF or TXT document first.")
    content = file.file.read(10 * 1024 * 1024 + 1)
    if not content:
        raise HTTPException(400, "The selected file is empty.")
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(413, "File too large. The upload limit is 10 MB.")
    content_type = file.content_type or "application/octet-stream"
    # Do not mutate the vector store while a research workflow is querying it.
    with RUN_LOCK:
        return rag_request("POST", "/upload", files={"file": (file.filename, content, content_type)})


@app.delete("/documents/{doc_id}")
def remove_document(doc_id: str) -> dict:
    """Delete one indexed document from the Day-17 vector store."""
    with RUN_LOCK:
        return rag_request("DELETE", f"/documents/{doc_id}")

@app.post("/research", response_model=ResearchResponse)
def research_endpoint(body: ResearchRequest, runner=Depends(get_runner)) -> dict:
    METRICS["research_requests"] += 1
    logger.info("research request received (%d characters)", len(body.question))
    try:
        result = runner(body.question)
    except ConfigError as error:
        METRICS["errors_config"] += 1
        logger.error("configuration error: %s", error)
        raise HTTPException(status_code=503, detail=str(error))
    except Exception:
        METRICS["errors_unexpected"] += 1
        logger.critical("unexpected failure in the research workflow", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal error while running the research workflow.")

    errors = [redact(e)[:300] for e in result.get("errors", [])]
    METRICS[f"status_{result['status']}"] += 1
    if result["status"] == "failed":
        logger.error("workflow failed: %s", errors)
        raise HTTPException(status_code=502, detail={"message": "A research agent failed.", "errors": errors})
    logger.info("research finished with status %s after %d revision(s)",
                result["status"], result["revision_count"])
    return {
        "question": body.question, "status": result["status"],
        "revision_count": result["revision_count"], "report": result["report"],
        "errors": errors, "trace": result["trace"],
    }

def run_job(job: dict, question: str, runner) -> None:
    LOCAL.events = job["events"]
    findings: list = []

    def keep_findings(q):
        final = runner(q)
        findings.extend(final.get("findings", []))
        return final

    try:
        result = research_endpoint(ResearchRequest(question=question), keep_findings)
        keys = ("source_type", "source_reference", "source_title", "text")
        result["evidence"] = [{k: f.get(k, "") for k in keys} for f in findings]
        job.update(result=result, state="finished")
    except HTTPException as error:
        detail = error.detail
        if isinstance(detail, dict):
            detail = " ".join([detail.get("message", ""), *detail.get("errors", [])])
        job.update(error=detail, state="failed")
    except Exception:
        logger.critical("web job failed", exc_info=True)
        job.update(error="Unexpected error. Check the terminal log.", state="failed")


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.post("/jobs")
def start_job(body: ResearchRequest, runner=Depends(get_runner)) -> dict:
    if any(j["state"] == "running" for j in JOBS.values()):
        raise HTTPException(409, "A research run is already in progress. Wait for it to finish.")
    job_id = uuid.uuid4().hex
    JOBS[job_id] = {"state": "running", "events": []}
    threading.Thread(target=run_job, args=(JOBS[job_id], body.question, runner), daemon=True).start()
    return {"job_id": job_id}


@app.get("/jobs/{job_id}")
def job_status(job_id: str) -> dict:
    if job_id not in JOBS:
        raise HTTPException(404, "Run not found. The service may have restarted.")
    return JOBS[job_id]


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="0.0.0.0", port=8001)
