"""Day-23's LangGraph workflow routing, driven through its own dummy agents (scenario dict)."""
import pytest

from research_graph import MAX_REVISIONS, agents_run, run


@pytest.mark.parametrize("scenario,status,path,revisions", [
    ({}, "approved", "research analyzer critic writer", 0),
    ({"reviews": ["missing_evidence", "ok"]}, "approved",
     "research analyzer critic research analyzer critic writer", 1),
    ({"reviews": ["weak_analysis", "ok"]}, "approved",
     "research analyzer critic analyzer critic writer", 1),
    ({"no_evidence": True}, "insufficient_evidence", "research", 0),
], ids=["straight path", "missing evidence", "weak analysis", "no evidence"])
def test_routes(scenario, status, path, revisions):
    result = run(scenario)
    assert result["status"] == status
    assert agents_run(result) == path.split()
    assert result["revision_count"] == revisions


def test_revision_limit_ends_in_manual_review_with_limitations():
    result = run({"reviews": ["missing_evidence"]})
    assert result["status"] == "needs_manual_review"
    assert result["revision_count"] == MAX_REVISIONS
    assert "Limitations" in result["report"]


def test_nothing_supported_never_calls_the_writer():
    result = run({"reviews": ["nothing_supported"]})
    assert result["status"] == "insufficient_evidence"
    assert "writer" not in agents_run(result)


def test_critic_feedback_reaches_research_on_revision():
    assert "using feedback" in run({"reviews": ["missing_evidence", "ok"]})["findings"][-1]["text"]


def test_same_rejected_claim_stops_revisions_early():
    from research_graph import Claim

    def repeats_one_wrong_claim(state):
        return {"claims": [Claim(claim_id="C1", text="Same wrong claim", evidence_ids=["E1"]),
                           Claim(claim_id="C2", text="A good claim", evidence_ids=["E1"])]}

    result = run({"reviews": ["stuck"], "analyzer": repeats_one_wrong_claim})
    assert result["status"] == "needs_manual_review" and result["revision_count"] == 1
    assert "did not fix" in " ".join(result["trace"])
    assert "Same wrong claim" not in result["report"].split("Limitations")[0]


@pytest.mark.parametrize("agent", ["coordinator", "research", "analyzer", "critic", "writer"])
def test_agent_crash_becomes_a_recorded_failure(agent):
    result = run({"fail": agent})
    assert result["status"] == "failed"
    assert result["errors"] and "forced test error" in result["errors"][0]


def test_invalid_source_scope_is_recorded_as_failure():
    result = run({"planner": lambda q: {"sub_questions": ["A?"], "source_scope": "internet"}})
    assert result["status"] == "failed" and "invalid source_scope" in result["errors"][0]


def test_each_run_starts_with_clean_state():
    first, second = run({"reviews": ["missing_evidence"]}), run()
    assert first["revision_count"] == MAX_REVISIONS and second["revision_count"] == 0
    assert len(second["findings"]) == 1 and not second["errors"]
