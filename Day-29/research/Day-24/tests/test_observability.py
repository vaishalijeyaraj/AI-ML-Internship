"""Logging around Day-23's agents: progress is recorded, secrets are not, and Day-23's [RETRY] capture works."""
import logging
import sys

import pytest

import observability
from communication_log import Tee, run_and_record
from logging_config import redact, setup_logging
from observability import log_run, logged, wrap_agents
from research_graph import build_graph, initial_state

FAKE_GROQ_KEY = "gsk_TESTKEY1234567890abcdef"


def run_wrapped(agents):
    return build_graph(wrap_agents(agents)).invoke(initial_state("q"), {"recursion_limit": 40})


# ---------- the wrapper ----------
def test_wrapper_returns_the_original_result_and_logs_start_and_completion(workflow_logs):
    assert logged("demo", lambda state: {"ok": 1})({"findings": [], "claims": []}) == {"ok": 1}
    messages = [r.getMessage() for r in workflow_logs.records]
    assert "demo started" in messages and any(m.startswith("demo completed in") for m in messages)


def test_wrapper_reraises_the_original_exception_and_logs_error_with_traceback(workflow_logs):
    def broken(state):
        raise KeyError("boom")

    with pytest.raises(KeyError):
        logged("demo", broken)({})
    error = next(r for r in workflow_logs.records if r.levelno == logging.ERROR)
    assert "demo failed" in error.getMessage() and error.exc_info is not None


def test_wrapper_keeps_the_original_function_reachable():
    original = lambda state: {}
    assert logged("x", original).__wrapped__ is original


def test_wrap_agents_leaves_non_callables_alone():
    wrapped = wrap_agents({"reviews": ["ok"], "research": lambda s: {}})
    assert wrapped["reviews"] == ["ok"] and callable(wrapped["research"])


def test_all_five_agents_are_logged_through_the_real_graph(workflow_logs, fake_agents):
    result = run_wrapped(fake_agents)
    assert result["status"] == "approved" and result["report"] == "the report"
    info = [r.getMessage() for r in workflow_logs.records if r.levelno == logging.INFO]
    for agent in ("planner", "research", "analyzer", "critic", "writer"):
        assert f"{agent} started" in info


def test_debug_log_shows_what_each_worker_agent_was_handed(workflow_logs, fake_agents):
    run_wrapped(fake_agents)
    assert any(r.levelno == logging.DEBUG and "analyzer input: 1 finding(s)" in r.getMessage()
               for r in workflow_logs.records)


def test_agent_failure_is_logged_and_day23_still_records_it(workflow_logs, fake_agents):
    def crashing_critic(state):
        raise RuntimeError("critic exploded")

    result = run_wrapped({**fake_agents, "critic": crashing_critic})
    assert result["status"] == "failed" and "critic exploded" in result["errors"][0]  # Day-23 behaviour intact
    assert any("critic failed" in r.getMessage() for r in workflow_logs.records if r.levelno == logging.ERROR)


# ---------- log_run: what Day-23's run_and_record captured ----------
def recorded(scenario):
    return run_and_record(build_graph(scenario), "q")


def test_log_run_logs_routing_at_info(workflow_logs):
    log_run(*recorded({}))
    info = [r.getMessage() for r in workflow_logs.records if r.levelno == logging.INFO]
    assert any(m.startswith("coordinator -> research") for m in info)
    assert any("run finished with status approved" in m for m in info)
    assert not [r for r in workflow_logs.records if r.levelno >= logging.WARNING]


def test_log_run_warns_about_revisions(workflow_logs):
    log_run(*recorded({"reviews": ["missing_evidence", "ok"]}))
    assert any("revisions used: 1" in r.getMessage() for r in workflow_logs.records
               if r.levelno == logging.WARNING)


def test_log_run_warns_when_manual_review_is_needed(workflow_logs):
    log_run(*recorded({"reviews": ["missing_evidence"]}))
    assert any("needs_manual_review" in r.getMessage() for r in workflow_logs.records
               if r.levelno == logging.WARNING)


def test_log_run_turns_printed_retry_notes_into_warnings(workflow_logs):
    def noisy_critic(state):
        print("[RETRY] Groq rate limit reached. Waiting 2 seconds (attempt 1/3)...")
        return {"review_scores": {"coverage": 8, "depth": 8, "coherence": 8},
                "unsupported_claim_ids": [], "feedback": "", "verdict": "approved"}

    final, steps = recorded({"critic": noisy_critic})
    assert any("[RETRY]" in note for step in steps if step["agent"] == "critic" for note in step["notes"])
    log_run(final, steps)
    assert any("[RETRY]" in r.getMessage() and r.levelno == logging.WARNING for r in workflow_logs.records)


def test_log_run_truncates_recorded_errors(workflow_logs):
    steps = [{"step": 1, "agent": "analyzer", "notes": [], "errors": ["x" * 1000]}]
    final = {"trace": [], "revision_count": 0, "status": "approved"}
    log_run(final, steps)
    assert max(len(r.getMessage()) for r in workflow_logs.records) < 400


def test_day23_tee_still_captures_printed_retry_lines():
    tee = Tee(sys.stdout)
    tee.write("[RETRY] Groq rate limit reached. Waiting 2 seconds\n")
    assert tee.take() == ["[RETRY] Groq rate limit reached. Waiting 2 seconds"]


# ---------- secret redaction ----------
def test_redact_removes_key_shapes_and_real_values(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "not-a-normal-looking-secret-value")
    text = (f"auth failed for {FAKE_GROQ_KEY}; tvly-abcdefghijk123; api_key=hunter2hunter2; "
            "Authorization: Bearer abcdefgh12345678; value not-a-normal-looking-secret-value")
    cleaned = redact(text)
    for secret in (FAKE_GROQ_KEY, "tvly-abcdefghijk123", "hunter2hunter2",
                   "abcdefgh12345678", "not-a-normal-looking-secret-value"):
        assert secret not in cleaned
    assert "[REDACTED]" in cleaned


def test_secrets_never_reach_the_log_file_even_inside_a_traceback(tmp_path, fake_agents):
    log_file = tmp_path / "app.log"
    logger = setup_logging(level="DEBUG", log_file=str(log_file))
    try:
        def leaky_critic(state):
            raise RuntimeError(f"401 for key {FAKE_GROQ_KEY}")

        run_wrapped({**fake_agents, "critic": leaky_critic})
        for handler in logger.handlers:
            handler.flush()
        content = log_file.read_text(encoding="utf-8")
        assert "critic failed" in content
        assert FAKE_GROQ_KEY not in content and "[REDACTED]" in content
    finally:
        setup_logging()


# ---------- setup behaviour ----------
def test_setup_logging_is_idempotent_and_writes_a_file(tmp_path):
    log_file = tmp_path / "nested" / "app.log"
    setup_logging(level="INFO", log_file=str(log_file))
    logger = setup_logging(level="INFO", log_file=str(log_file))
    try:
        assert len(logger.handlers) == 2  # console + file, not doubled
        logging.getLogger("research.test").info("hello log file")
        for handler in logger.handlers:
            handler.flush()
        assert "hello log file" in log_file.read_text(encoding="utf-8")
    finally:
        setup_logging()


def test_invalid_log_level_falls_back_to_info():
    try:
        assert setup_logging(level="LOUD").level == logging.INFO
    finally:
        setup_logging()


def test_logging_survives_an_unwritable_log_path(tmp_path):
    blocker = tmp_path / "blocker"
    blocker.write_text("a file, not a folder")
    try:
        assert len(setup_logging(log_file=str(blocker / "app.log")).handlers) == 1  # console only
    finally:
        setup_logging()
