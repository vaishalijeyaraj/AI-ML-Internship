"""API tests: status codes, response structure, invalid input, error handling."""
import threading
import time

import pytest

import api
from config import ConfigError
from research_graph import run as dummy_workflow

SECRET = "gsk_SUPERSECRETKEY1234567890"


# ---------- GET /health ----------
def test_health_returns_ok_when_the_key_is_set(client, monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok" and body["version"] == api.VERSION
    assert {"uptime_seconds", "config", "metrics"} <= body.keys()
    assert body["config"]["groq_api_key_set"] is True


def test_health_is_degraded_without_the_key(client):
    body = client.get("/health").json()
    assert body["status"] == "degraded" and body["config"]["groq_api_key_set"] is False


def test_health_never_exposes_secret_values(client, monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", SECRET)
    monkeypatch.setenv("TAVILY_API_KEY", "tvly-SUPERSECRET1234567890")
    text = client.get("/health").text
    assert SECRET not in text and "tvly-SUPERSECRET" not in text


def test_health_reports_where_day23_was_found(client):
    assert client.get("/health").json()["config"]["day23_path"].endswith("Day-23")


def test_health_counts_requests(client, with_runner):
    with_runner(lambda q: dummy_workflow(question=q))
    client.post("/research", json={"question": "What is our leave policy?"})
    metrics = client.get("/health").json()["metrics"]
    assert metrics["research_requests"] == 1 and metrics["status_approved"] == 1


# ---------- POST /research: success ----------
def test_research_returns_the_report_and_structure(client, with_runner):
    with_runner(lambda q: dummy_workflow(question=q))
    response = client.post("/research", json={"question": "What is our leave policy?"})
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"question", "status", "revision_count", "report", "errors", "trace"}
    assert body["status"] == "approved" and body["report"]
    assert body["question"] == "What is our leave policy?"


def test_question_whitespace_is_trimmed(client, with_runner):
    with_runner(lambda q: dummy_workflow(question=q))
    assert client.post("/research", json={"question": "   leave policy?   "}).json()["question"] == "leave policy?"


def test_manual_review_is_a_normal_200_with_its_status(client, with_runner):
    with_runner(lambda q: dummy_workflow({"reviews": ["missing_evidence"]}, q))
    response = client.post("/research", json={"question": "What is our leave policy?"})
    assert response.status_code == 200
    assert response.json()["status"] == "needs_manual_review"
    assert response.json()["revision_count"] == 2


def test_insufficient_evidence_is_a_normal_200(client, with_runner):
    with_runner(lambda q: dummy_workflow({"no_evidence": True}, q))
    assert client.post("/research", json={"question": "Anything at all?"}).json()["status"] == "insufficient_evidence"


# ---------- POST /research: invalid input ----------
@pytest.mark.parametrize("payload", [
    {}, {"question": ""}, {"question": "   "}, {"question": "hi"},
    {"question": "x" * 1001}, {"question": 123}, {"question": None}, {"wrong_field": "text"},
], ids=["no body fields", "empty", "spaces only", "too short", "too long",
        "number", "null", "wrong field"])
def test_invalid_input_returns_422(client, with_runner, payload):
    with_runner(lambda q: pytest.fail("the workflow must not run for invalid input"))
    assert client.post("/research", json=payload).status_code == 422


def test_non_json_body_returns_422(client):
    assert client.post("/research", content="not json",
                       headers={"Content-Type": "application/json"}).status_code == 422


def test_wrong_method_returns_405(client):
    assert client.get("/research").status_code == 405


def test_unknown_route_returns_404(client):
    assert client.get("/nope").status_code == 404


# ---------- POST /research: error handling ----------
def test_missing_api_key_returns_503_naming_the_variable_only(client):
    response = client.post("/research", json={"question": "What is our leave policy?"})
    assert response.status_code == 503
    assert "GROQ_API_KEY" in response.json()["detail"]


def test_config_error_from_the_runner_returns_503(client, with_runner):
    def broken(question):
        raise ConfigError("Missing required environment variable(s): GROQ_API_KEY")
    with_runner(broken)
    assert client.post("/research", json={"question": "valid question"}).status_code == 503


def test_agent_failure_returns_502_with_redacted_errors(client, with_runner):
    def failing(question):
        return {"status": "failed", "revision_count": 0, "report": "",
                "errors": [f"research: AuthenticationError: bad key {SECRET}"], "trace": []}
    with_runner(failing)
    response = client.post("/research", json={"question": "valid question"})
    assert response.status_code == 502
    assert SECRET not in response.text and "[REDACTED]" in response.text


def test_unexpected_crash_returns_500_without_internal_details(client, with_runner):
    def crash(question):
        raise RuntimeError(f"database exploded with {SECRET}")
    with_runner(crash)
    response = client.post("/research", json={"question": "valid question"})
    assert response.status_code == 500
    assert SECRET not in response.text and "exploded" not in response.text


def test_errors_are_counted_in_metrics(client, with_runner):
    with_runner(lambda q: (_ for _ in ()).throw(RuntimeError("boom")))
    client.post("/research", json={"question": "valid question"})
    assert client.get("/health").json()["metrics"]["errors_unexpected"] == 1


# ---------- the real runner (Day-23 wiring), with Day-23's graph runner stubbed ----------
FINAL = {"status": "approved", "trace": [], "revision_count": 0, "errors": [], "report": "r"}


def test_real_runner_wires_five_logged_day23_agents(monkeypatch):
    import analyzer_agent, coordinator_agent, critic_agent, research_agent, writer_agent
    from day23_link import DAY23_DIR
    seen = {}
    monkeypatch.setenv("GROQ_API_KEY", "gsk_dummykey1234567890")
    monkeypatch.setattr(api, "build_graph", lambda agents: seen.setdefault("agents", agents) and "GRAPH")
    monkeypatch.setattr(api, "run_and_record", lambda graph, question: (FINAL, []))
    assert api.real_runner("a question")["status"] == "approved"
    expected = {"planner": coordinator_agent.plan_research, "research": research_agent.research,
                "analyzer": analyzer_agent.analyze, "critic": critic_agent.critique,
                "writer": writer_agent.write_report}
    assert set(seen["agents"]) == set(expected)
    for name, original in expected.items():
        assert seen["agents"][name].__wrapped__ is original  # the real Day-23 function, logged
        assert DAY23_DIR in __import__("pathlib").Path(original.__code__.co_filename).resolve().parents


def test_real_runner_needs_the_key_before_doing_anything(monkeypatch):
    monkeypatch.setattr(api, "run_and_record", lambda *a: pytest.fail("must not run without a key"))
    with pytest.raises(ConfigError):
        api.real_runner("a question")


def test_research_runs_are_serialised_by_the_lock(monkeypatch):
    """run_and_record redirects stdout process-wide, so two runs must never overlap."""
    active, peak, guard = [0], [0], threading.Lock()

    def slow_run(graph, question):
        with guard:
            active[0] += 1
            peak[0] = max(peak[0], active[0])
        time.sleep(0.05)
        with guard:
            active[0] -= 1
        return FINAL, []

    monkeypatch.setenv("GROQ_API_KEY", "gsk_dummykey1234567890")
    monkeypatch.setattr(api, "build_graph", lambda agents: "GRAPH")
    monkeypatch.setattr(api, "run_and_record", slow_run)
    threads = [threading.Thread(target=api.real_runner, args=("q",)) for _ in range(4)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert peak[0] == 1
