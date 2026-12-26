"""Offline tests for the three Day 29 changes. No API calls."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research" / "Day-23"))

import analyzer_agent as A  # noqa: E402
import critic_agent as C  # noqa: E402
import research_agent as R  # noqa: E402
import research_graph as G  # noqa: E402

URL = "https://example.edu/handbook/leave"
TITLE = "Staff Handbook - Example University"
TABLE = "Clerical staff vacation: 1 year 10 days."


def finding(text=TABLE, title=TITLE):
    return {"evidence_id": "E1", "sub_question": "A?", "text": text, "source_type": "web",
            "source_reference": URL, "source_title": title}


def state(claim, found):
    return {"question": "q", "sub_questions": ["A?"], "source_scope": "web", "findings": [found],
            "claims": [{"claim_id": "C1", "text": claim, "evidence_ids": ["E1"]}], "feedback": ""}


def approving(quote):
    """A model that wrongly approves, as in the second live run."""
    return {"checks": [{"claim_id": "C1", "supported": True, "quotes": [quote]}],
            "coverage": 9, "depth": 9, "coherence": 9}


def test_both_prompts_show_title_and_url():
    s = state("x", finding())
    for prompt in (A.build_prompt(s, "A?", s["findings"]), C.build_prompt(s)):
        assert TITLE in prompt and URL in prompt


def test_web_search_keeps_the_page_title(monkeypatch):
    import types

    class Client:
        def __init__(self, **_): pass
        def search(self, *_, **__):
            return {"results": [{"content": "c", "url": URL, "title": TITLE}]}

    monkeypatch.setitem(sys.modules, "tavily", types.SimpleNamespace(TavilyClient=Client))
    monkeypatch.setenv("TAVILY_API_KEY", "test")
    assert R.search_web("q")[0]["source_title"] == TITLE


def test_industry_claim_from_one_university_is_rejected_even_if_model_approves():
    s = state("US private industry workers get 10 days after 1 year.", finding())
    result = C.judge(s, approving("1 year 10 days"))
    assert result["unsupported_claim_ids"] == ["C1"] and result["verdict"] != "approved"


def test_attributed_claim_is_accepted():
    s = state("Example University clerical staff get 10 days after 1 year.", finding())
    assert C.judge(s, approving("1 year 10 days"))["verdict"] == "approved"


def test_industry_claim_with_industry_source_is_accepted():
    found = finding("Private industry workers average 11 days after 1 year.", "Benefits survey")
    s = state("Private industry workers average 11 days after 1 year.", found)
    assert C.judge(s, approving("average 11 days after 1 year"))["verdict"] == "approved"


def run_with_gaps(gap_lists):
    """Run the real graph; the Critic reports the given gaps review by review."""
    calls = []

    def critic(s):
        gaps = gap_lists[min(len(calls), len(gap_lists) - 1)]
        calls.append(1)
        verdict = "weak_analysis" if gaps else "approved"
        return {"review_scores": {}, "unsupported_claim_ids": [], "gap_questions": gaps,
                "verdict": verdict, "feedback": "gap" if gaps else ""}

    return G.run({"critic": critic}), len(calls)


def test_same_gap_twice_stops_and_is_not_approved():
    result, reviews = run_with_gaps([["B?"]])
    assert reviews == 2 and result["revision_count"] == 1
    assert result["status"] == "needs_manual_review"


def test_changing_gaps_keep_revising_up_to_the_limit():
    result, reviews = run_with_gaps([["B?", "C?"], ["C?"], []])
    assert reviews == 3 and result["status"] == "approved"
