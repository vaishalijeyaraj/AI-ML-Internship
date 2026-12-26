"""Offline checks for the Research Agent inside the graph (no API calls)."""
import json
from functools import partial
from types import SimpleNamespace

from research_agent import clean_url, keep_relevant, research
from research_graph import initial_state, build_graph


def model(score: int):
    """Fake Groq: gives every passage the same score, and writes new queries."""
    def create(messages, **_):
        prompt = messages[0]["content"]
        if '"queries"' in prompt:
            count = prompt.split('"queries": [')[1].split(" ")[0]
            data = {"queries": ["new query"] * int(count)}
        else:
            count = prompt.split('"scores": [')[1].split(" ")[0]
            data = {"scores": [score] * int(count)}
        message = SimpleNamespace(content=json.dumps(data))
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])
    return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))


def searcher(kind: str, calls: list, broken: bool = False):
    def search(query):
        calls.append((kind, query))
        if broken:
            raise OSError("service is down")
        return [{"text": f"{kind}: {query}", "source_type": kind,
                 "source_reference": f"{kind}/{query}"}]
    return search


def run_graph(scope, score=9, down=(), reviews=("ok",)):
    calls = []
    agent = partial(
        research, client=model(score),
        web=searcher("web", calls, "web" in down),
        internal=searcher("internal", calls, "internal" in down),
    )
    plan = lambda question: {"sub_questions": ["A?", "B?", "C?"], "source_scope": scope}
    graph = build_graph({"planner": plan, "research": agent, "reviews": list(reviews)})
    result = graph.invoke(initial_state("q"), {"recursion_limit": 40})
    return result, {kind for kind, _ in calls}, calls


def run():
    result, used, _ = run_graph("internal")
    assert used == {"internal"} and result["status"] == "approved"
    print("[PASS] internal scope never calls web search")

    assert run_graph("web")[1] == {"web"}
    assert run_graph("both")[1] == {"web", "internal"}
    print("[PASS] web and both use the right sources")

    result, used, _ = run_graph("internal", score=3)
    assert used == {"internal"} and result["findings"] == []
    assert result["status"] == "insufficient_evidence"
    print("[PASS] nothing relevant internally: stays missing, no web fallback")

    result, used, _ = run_graph("internal", down=("internal",))
    assert used == {"internal"} and result["status"] == "failed"
    print("[PASS] RAG API down: status failed, no web fallback")

    result, _, _ = run_graph("both", down=("web",))
    assert result["status"] == "approved" and len(result["errors"]) == 3
    print("[PASS] web down: internal evidence kept, errors recorded")

    result, _, calls = run_graph("web", reviews=("missing_evidence", "ok"))
    assert ("web", "new query") in calls
    ids = [f["evidence_id"] for f in result["findings"]]
    assert len(ids) == len(set(ids)) == 6  # 3 sub-questions x (old + new query)
    print("[PASS] revision uses new queries, keeps old evidence, no duplicates")

    five = [{"text": str(i)} for i in range(5)]
    assert len(keep_relevant(model(9), "A?", five)) == 3
    print("[PASS] at most 3 results are kept per search")

    def same_page(query):
        return [{"text": part, "source_type": "web",
                 "source_reference": f"https://example.com/page{part}"}
                for part in ("", "#main")]

    state = {**initial_state("q"), "sub_questions": ["A?"], "source_scope": "web"}
    assert len(research(state, client=model(9), web=same_page)["findings"]) == 1
    print("[PASS] the same page is saved only once")

    import io, json as _json, urllib.request as _rq
    sent = {}
    class Reply(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): return False
    def fake_urlopen(request, timeout):
        sent["body"] = _json.loads(request.data)
        return Reply(_json.dumps({"sources": [
            {"text": "the vacation time ca", "continuation": "n be used after 90 days.",
             "filename": "handbook.txt", "chunk_index": 30}]}).encode())
    real, _rq.urlopen = _rq.urlopen, fake_urlopen
    try:
        from research_agent import search_internal
        got = search_internal("vacation")
    finally:
        _rq.urlopen = real
    assert got[0]["text"] == "the vacation time can be used after 90 days."
    assert sent["body"]["retrieve_only"] and sent["body"]["include_continuation"]
    print("[PASS] internal search asks for continuations, skips the API's answer and joins the text")

    one_chunk = lambda query: [{"text": "Vacation 10 days. Sick leave 8 days.",
                                "source_type": "internal", "source_reference": "handbook, chunk 30"}]
    state = {**initial_state("q"), "sub_questions": ["A?", "B?"], "source_scope": "internal"}
    found = research(state, client=model(9), internal=one_chunk)["findings"]
    assert {f["sub_question"] for f in found} == {"A?", "B?"}
    assert len({f["evidence_id"] for f in found}) == 2
    print("[PASS] one passage can answer two sub-questions")

    assert clean_url("https://support@beam.ai/a#b") == "https://beam.ai/a"
    print("[PASS] stray text is removed from URLs")
