"""Thin FastAPI layer around Day-23's multi-agent workflow.

Run (from the Day-24 folder):  uvicorn api:app --port 8001      (the RAG API keeps port 8000)
Docs: http://localhost:8001/docs
Endpoints:  GET /health   POST /research
Day-23's agents and graph are imported from the sibling Day-23 folder; nothing is copied or changed.
"""
import logging
import threading
import time
from collections import Counter

import config  # noqa: F401  (must come first: it links Day-23 and loads the Day-24 .env)
from config import ConfigError, config_summary, require_keys
from fastapi import Depends, FastAPI, HTTPException
from logging_config import redact, setup_logging
from observability import log_run, wrap_agents
from pydantic import BaseModel, ConfigDict, Field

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


def real_runner(question: str) -> dict:
    """Runs Day-23's real five-agent graph, with logging wrapped around each agent."""
    require_keys()
    agents = wrap_agents({
        "planner": plan_research, "research": research, "analyzer": analyze,
        "critic": critique, "writer": write_report,
    })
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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="0.0.0.0", port=8001)
