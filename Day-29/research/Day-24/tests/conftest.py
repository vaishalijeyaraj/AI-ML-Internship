"""Shared fixtures. Every test runs offline: no Groq, Tavily or RAG API is ever called."""
import hashlib
import json
import logging
import os
import tempfile
from pathlib import Path

# Must be set BEFORE api is imported, or the tests would write into the real logs/app.log
os.environ["LOG_FILE"] = os.path.join(tempfile.gettempdir(), "research-assistant-tests.log")

import pytest
from fastapi.testclient import TestClient

import api
from analyzer_agent import fake_client  # Day-23's fake Groq: replies in order, can raise errors
from day23_link import DAY23_DIR
from research_graph import initial_state  # Day-23


def snapshot(root: Path) -> dict:
    """Every file (size + sha256) and every directory under root. Used to prove nothing changed."""
    result = {}
    for path in sorted(root.rglob("*")):
        rel = str(path.relative_to(root))
        result[rel + ("/" if path.is_dir() else "")] = (
            "dir" if path.is_dir() else (path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())
        )
    return result


@pytest.fixture(scope="session", autouse=True)
def day23_must_not_change():
    """Fails the whole test session if ANY file or folder in Day-23 is added, changed or removed."""
    before = snapshot(DAY23_DIR)
    yield
    after = snapshot(DAY23_DIR)
    added, removed = sorted(set(after) - set(before)), sorted(set(before) - set(after))
    changed = sorted(k for k in before.keys() & after.keys() if before[k] != after[k])
    assert before == after, f"Day-23 was modified! added={added} removed={removed} changed={changed}"


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    """No real keys in tests, so any accidental real call fails loudly instead of billing."""
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.delenv("TAVILY_API_KEY", raising=False)
    api.METRICS.clear()


@pytest.fixture
def llm():
    """Factory: llm('reply 1', 'reply 2') -> a fake Groq client."""
    return fake_client


@pytest.fixture
def plan_reply():
    def make(questions, scope="web"):
        return json.dumps({"sub_questions": questions, "source_scope": scope})
    return make


@pytest.fixture
def fake_agents():
    """Five simple stand-ins for the real agents, in the shape Day-23's build_graph expects."""
    def planner(question):
        return {"sub_questions": ["A?", "B?", "C?"], "source_scope": "web"}

    def research(state):
        return {"findings": [{"evidence_id": "E1", "sub_question": "A?", "text": "evidence",
                              "source_type": "web", "source_reference": "https://example.com"}]}

    def analyzer(state):
        return {"claims": [{"claim_id": "C1", "text": "a claim", "evidence_ids": ["E1"]}]}

    def critic(state):
        return {"review_scores": {"coverage": 8, "depth": 8, "coherence": 8},
                "unsupported_claim_ids": [], "feedback": "", "verdict": "approved"}

    def writer(state):
        return {"report": "the report"}

    return {"planner": planner, "research": research, "analyzer": analyzer,
            "critic": critic, "writer": writer}


@pytest.fixture
def workflow_logs(caplog):
    caplog.set_level(logging.DEBUG, logger="research")
    return caplog


@pytest.fixture
def client():
    return TestClient(api.app)


@pytest.fixture
def with_runner():
    """Swap the workflow behind POST /research for a fake one; always restored."""
    def install(runner):
        api.app.dependency_overrides[api.get_runner] = lambda: runner
    yield install
    api.app.dependency_overrides.clear()
