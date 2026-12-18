"""Unit tests for each Day-23 agent on its own. Groq and the RAG API are replaced by fakes."""
import json
import urllib.request

import pytest

from analyzer_agent import analyze
from coordinator_agent import plan_research
from critic_agent import critique, make_state
from research_agent import clean_url, keep_relevant, research
from research_graph import initial_state
from research_tests import model as relevance_model, searcher
from writer_agent import write_report


class TestCoordinator:
    def test_valid_plan_is_accepted(self, llm, plan_reply):
        plan = plan_research("x", llm(plan_reply(["A?", "B?", "C?"], "internal")), documents=[])
        assert plan == {"sub_questions": ["A?", "B?", "C?"], "source_scope": "internal"}

    def test_more_than_five_sub_questions_are_cut_to_five(self, llm, plan_reply):
        reply = plan_reply([f"Q{i}?" for i in range(8)])
        assert len(plan_research("x", llm(reply), documents=[])["sub_questions"]) == 5

    def test_bad_output_is_retried_once(self, llm, plan_reply):
        good = plan_reply(["A?", "B?", "C?"], "internal")
        assert plan_research("x", llm("not json", good), documents=[])["source_scope"] == "internal"

    @pytest.mark.parametrize("questions,scope,message", [
        (["A?", "B?", "C?"], "internet", "source_scope"),
        (["A?", "a?", "B?"], "web", "need at least 3"),
    ])
    def test_invalid_plans_are_rejected_after_retry(self, llm, plan_reply, questions, scope, message):
        reply = plan_reply(questions, scope)
        with pytest.raises(ValueError, match=message):
            plan_research("x", llm(reply, reply), documents=[])

    def test_empty_question_is_rejected_without_calling_the_model(self, llm):
        with pytest.raises(ValueError, match="empty"):
            plan_research("   ", llm(), documents=[])


class TestResearch:
    def _state(self, scope):
        return {**initial_state("q"), "sub_questions": ["A?"], "source_scope": scope}

    def test_internal_scope_never_calls_web_search(self):
        calls = []
        research(self._state("internal"), client=relevance_model(9),
                 web=searcher("web", calls), internal=searcher("internal", calls))
        assert {kind for kind, _ in calls} == {"internal"}

    def test_both_scope_uses_web_and_internal(self):
        calls = []
        research(self._state("both"), client=relevance_model(9),
                 web=searcher("web", calls), internal=searcher("internal", calls))
        assert {kind for kind, _ in calls} == {"web", "internal"}

    def test_failing_service_raises_instead_of_inventing_evidence(self):
        with pytest.raises(Exception):
            research(self._state("internal"), client=relevance_model(9),
                     internal=searcher("internal", [], broken=True))

    def test_irrelevant_passages_are_dropped(self):
        assert research(self._state("internal"), client=relevance_model(2),
                        internal=searcher("internal", []))["findings"] == []

    def test_at_most_three_results_kept_per_search(self):
        assert len(keep_relevant(relevance_model(9), "A?", [{"text": str(i)} for i in range(5)])) == 3

    def test_same_page_saved_once(self):
        def same_page(query):
            return [{"text": t, "source_type": "web", "source_reference": f"https://example.com/p{t}"}
                    for t in ("", "#main")]
        assert len(research(self._state("web"), client=relevance_model(9), web=same_page)["findings"]) == 1

    def test_clean_url_removes_stray_text(self):
        assert clean_url("https://support@beam.ai/a#b") == "https://beam.ai/a"

    def test_internal_search_calls_the_rag_api_with_retrieve_only(self, monkeypatch):
        import io
        sent = {}

        class Reply(io.BytesIO):
            def __enter__(self): return self
            def __exit__(self, *a): return False

        def fake_urlopen(request, timeout):
            sent["body"] = json.loads(request.data)
            return Reply(json.dumps({"sources": [{"text": "vacation time ca", "continuation": "n be used.",
                                                  "filename": "handbook.txt", "chunk_index": 3}]}).encode())

        monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
        from research_agent import search_internal
        got = search_internal("vacation")
        assert got[0]["text"] == "vacation time can be used."
        assert sent["body"]["retrieve_only"] is True


def _finding(number, sub_question):
    return {"evidence_id": f"E{number}", "text": f"text{number}",
            "source_reference": "r", "sub_question": sub_question}


def _claims(*ids):
    return json.dumps({"claims": [{"text": f"Claim {i}", "evidence_ids": [i]} for i in ids]})


@pytest.fixture
def analyzer_state():
    return {"question": "q", "sub_questions": ["A?"], "claims": [], "feedback": "",
            "findings": [_finding(1, "A?")]}


class TestAnalyzer:
    def test_claim_keeps_its_evidence_id(self, llm, analyzer_state):
        assert analyze(analyzer_state, llm(_claims("E1")))["claims"][0]["evidence_ids"] == ["E1"]

    def test_made_up_evidence_id_is_retried(self, llm, analyzer_state):
        assert analyze(analyzer_state, llm(_claims("E9"), _claims("E1")))["claims"]

    def test_invalid_claim_is_dropped_and_recorded(self, llm, analyzer_state):
        result = analyze(analyzer_state, llm(_claims("E1", "E9"), _claims("E1", "E9")))
        assert len(result["claims"]) == 1 and result["errors"]

    def test_no_usable_claims_raises(self, llm, analyzer_state):
        with pytest.raises(ValueError, match="no usable claims"):
            analyze(analyzer_state, llm(_claims("E9"), _claims("E9")))

    def test_no_evidence_raises(self, llm, analyzer_state):
        with pytest.raises(ValueError, match="no evidence"):
            analyze({**analyzer_state, "findings": []}, llm())

    def test_each_sub_question_gets_only_its_own_evidence(self, llm, analyzer_state):
        two = {**analyzer_state, "sub_questions": ["A?", "B?"],
               "findings": [_finding(1, "A?"), _finding(2, "B?")]}
        prompts = []
        result = analyze(two, llm(_claims("E1"), _claims("E2"), prompts=prompts))
        assert [c["claim_id"] for c in result["claims"]] == ["C1", "C2"]
        assert "text2" not in prompts[0] and "text1" not in prompts[1]

    def test_one_failed_sub_question_does_not_stop_the_others(self, llm, analyzer_state):
        two = {**analyzer_state, "sub_questions": ["A?", "B?"],
               "findings": [_finding(1, "A?"), _finding(2, "B?")]}
        result = analyze(two, llm(RuntimeError("rate limit"), _claims("E2")))
        assert len(result["claims"]) == 1 and result["errors"]

    def test_critic_feedback_reaches_the_prompt(self, llm, analyzer_state):
        prompts = []
        state = {**analyzer_state, "feedback": "Compare the sources",
                 "claims": [{"claim_id": "C1", "text": "Old claim", "evidence_ids": ["E1"]}]}
        analyze(state, llm(_claims("E1"), prompts=prompts))
        assert "Compare the sources" in prompts[0] and "Old claim" in prompts[0]

    def test_json_rejection_falls_back_to_plain_mode(self, llm, analyzer_state):
        assert analyze(analyzer_state, llm(RuntimeError("json_validate_failed"), _claims("E1")))["claims"]


def _review(llm, supported=True, quote="Staff get 10 days", checks=True, score=9):
    item = {"claim_id": "C1", "supported": supported, "quote": quote, "problem": "wrong"}
    return llm(json.dumps({"checks": [item] if checks else [],
                           "coverage": score, "depth": score, "coherence": score}))


@pytest.fixture
def critic_state():
    return make_state([("Staff get 10 days", ["E1"])], [("E1", "A?", "Staff get 10 days.")])


class TestCritic:
    def test_supported_claim_with_real_quote_is_approved(self, llm, critic_state):
        assert critique(critic_state, _review(llm))["verdict"] == "approved"

    @pytest.mark.parametrize("options", [
        {"supported": False}, {"quote": "Staff get 30 days"}, {"checks": False},
    ], ids=["unsupported", "made-up quote", "not checked"])
    def test_bad_claims_are_rejected(self, llm, critic_state, options):
        assert critique(critic_state, _review(llm, **options))["unsupported_claim_ids"] == ["C1"]

    def test_low_score_is_rejected_with_feedback(self, llm, critic_state):
        result = critique(critic_state, _review(llm, score=5))
        assert result["verdict"] != "approved" and result["feedback"]

    def test_internal_gap_does_not_force_a_new_search(self, llm, critic_state):
        state = {**critic_state, "sub_questions": ["A?", "B?"]}
        assert critique(state, _review(llm))["verdict"] == "approved"

    def test_web_gap_asks_for_more_research(self, llm, critic_state):
        state = {**critic_state, "sub_questions": ["A?", "B?"], "source_scope": "web"}
        assert critique(state, _review(llm))["verdict"] == "missing_evidence"

    def test_review_without_scores_is_an_error(self, llm, critic_state):
        with pytest.raises(ValueError, match="missing checks or scores"):
            critique(critic_state, llm(json.dumps({"checks": []})))


@pytest.fixture
def writer_state():
    return {
        "question": "q", "source_scope": "internal", "status": "needs_manual_review",
        "feedback": "C2 is wrong", "errors": [], "sub_questions": ["A?", "B?"],
        "findings": [{"evidence_id": "E1", "sub_question": "A?", "source_reference": "doc, chunk 1"},
                     {"evidence_id": "E2", "sub_question": "B?", "source_reference": "doc, chunk 2"}],
        "claims": [{"claim_id": "C1", "text": "Good claim", "evidence_ids": ["E1"]},
                   {"claim_id": "C2", "text": "Bad claim", "evidence_ids": ["E2"]}],
        "unsupported_claim_ids": ["C2"],
    }


class TestWriter:
    def test_checked_claims_are_cited_and_listed(self, llm, writer_state):
        report = write_report(writer_state, llm('{"claim_ids": ["C1"]}'))["report"]
        assert "Good claim [1]" in report and "1. doc, chunk 1" in report

    def test_rejected_claim_and_its_source_are_left_out(self, llm, writer_state):
        report = write_report(writer_state, llm('{"claim_ids": ["C1"]}'))["report"]
        assert "Bad claim" not in report.split("## Limitations")[0] and "chunk 2" not in report

    def test_gaps_and_review_problems_are_stated(self, llm, writer_state):
        report = write_report(writer_state, llm('{"claim_ids": ["C1"]}'))["report"]
        assert "Needs manual review" in report and "No checked finding" in report

    def test_bad_summary_choice_falls_back_safely(self, llm, writer_state):
        result = write_report(writer_state, llm('{"claim_ids": ["C9"]}'))
        assert "Good claim" in result["report"] and result["errors"]

    def test_no_supported_claims_raises(self, llm, writer_state):
        writer_state["unsupported_claim_ids"] = ["C1", "C2"]
        with pytest.raises(ValueError, match="no checked claims"):
            write_report(writer_state, llm())
