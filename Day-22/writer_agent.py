"""Phase 3, step 5: the Writer builds the report from claims that passed the Critic.

Run:  python writer_agent.py   (offline checks, no API calls)

The LLM only CHOOSES which claims go in the summary. Every sentence about the
topic is copied from a checked claim, so the Writer cannot add unchecked facts.
"""
import json
import os

from analyzer_agent import ask_model, fake_client
from research_graph import supported_claims

SUMMARY_SIZE = 3


def pick_summary(state: dict, claims: list, client) -> tuple[list, list]:
    listing = "\n".join(f"{c['claim_id']}: {c['text']}" for c in claims)
    prompt = (
        f"Choose the {SUMMARY_SIZE} claims that best answer the question.\n"
        f"Question: {state['question']}\n{listing}\n"
        'Return only JSON: {"claim_ids": ["C1"]}'
    )
    try:
        raw = ask_model(client, [{"role": "user", "content": prompt}])
        ids = json.loads(raw)["claim_ids"]
        chosen = [c for i in dict.fromkeys(ids) for c in claims if c["claim_id"] == i]
        if not chosen:
            raise ValueError("no known claim IDs returned")
        return chosen[:SUMMARY_SIZE], []
    except Exception as error:  # the report must still be written
        return claims[:SUMMARY_SIZE], [f"writer: used the first claims instead: {error}"]


def build_report(state: dict, claims: list, summary: list) -> str:
    findings = {f["evidence_id"]: f for f in state["findings"]}
    sources: list[str] = []

    def cite(claim) -> str:
        numbers = []
        for evidence_id in claim["evidence_ids"]:
            reference = findings[evidence_id]["source_reference"]
            if reference not in sources:
                sources.append(reference)
            numbers.append(sources.index(reference) + 1)
        return "".join(f"[{n}]" for n in sorted(set(numbers)))

    lines = [f"# {state['question']}", "",
             f"Status: {state['status']} | Sources searched: {state['source_scope']}",
             "", "## Summary"]
    lines += [f"- {c['text']} {cite(c)}" for c in summary]

    lines += ["", "## Detailed findings"]
    gaps = []
    for sub_question in state["sub_questions"]:
        ids = {i for i, f in findings.items() if f["sub_question"] == sub_question}
        related = [c for c in claims if ids & set(c["evidence_ids"])]
        lines += ["", f"### {sub_question}"]
        lines += [f"- {c['text']} {cite(c)}" for c in related]
        if not related:
            gaps.append(sub_question)
            lines.append("No checked finding for this question.")

    rejected = len(state["claims"]) - len(claims)
    lines += ["", "## Limitations"]
    if state["status"] == "needs_manual_review":
        lines.append(f"- **Needs manual review.** Open problems: {state['feedback']}")
    if rejected:
        lines.append(f"- {rejected} claim(s) failed the check and were left out.")
    if gaps:
        lines.append(f"- {len(gaps)} question(s) have no checked finding. This does not "
                     "prove the information does not exist.")
    if state["errors"]:
        lines.append(f"- {len(state['errors'])} step(s) reported an error; see the run log.")
    if state["source_scope"] != "internal":
        lines.append("- Web pages were filtered for relevance, not reliability.")
    lines.append("- Claims were checked by a language model, which can make mistakes.")

    lines += ["", "## Sources"]
    lines += [f"{n}. {reference}" for n, reference in enumerate(sources, 1)]
    return "\n".join(lines)


def write_report(state: dict, client=None) -> dict:
    claims = supported_claims(state)
    if not claims:
        raise ValueError("there are no checked claims to report")
    if client is None:
        from groq import Groq

        client = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=30, max_retries=1)
    summary, errors = pick_summary(state, claims, client)
    report = build_report({**state, "errors": state["errors"] + errors}, claims, summary)
    return {"report": report, "errors": errors}


# ---------- Offline checks ----------
def offline_checks():
    state = {
        "question": "q", "source_scope": "internal", "status": "needs_manual_review",
        "feedback": "C2 is wrong", "errors": [], "sub_questions": ["A?", "B?"],
        "findings": [
            {"evidence_id": "E1", "sub_question": "A?", "source_reference": "doc, chunk 1"},
            {"evidence_id": "E2", "sub_question": "B?", "source_reference": "doc, chunk 2"},
        ],
        "claims": [{"claim_id": "C1", "text": "Good claim", "evidence_ids": ["E1"]},
                   {"claim_id": "C2", "text": "Bad claim", "evidence_ids": ["E2"]}],
        "unsupported_claim_ids": ["C2"],
    }
    report = write_report(state, fake_client('{"claim_ids": ["C1"]}'))["report"]
    assert "Good claim [1]" in report and "1. doc, chunk 1" in report
    print("[PASS] Checked claims are cited and listed")
    assert "Bad claim" not in report.split("## Limitations")[0] and "chunk 2" not in report
    print("[PASS] A rejected claim and its source are left out")
    assert "Needs manual review" in report and "No checked finding" in report
    print("[PASS] Gaps and review problems are stated")

    result = write_report(state, fake_client('{"claim_ids": ["C9"]}'))
    assert "Good claim" in result["report"] and result["errors"]
    print("[PASS] A bad summary choice falls back safely")


if __name__ == "__main__":
    offline_checks()
