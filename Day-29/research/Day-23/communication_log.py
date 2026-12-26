"""Records every step of a run, so the agents' communication can be shown.

log.json only keeps the FINAL state. This module keeps what each agent received and
returned, in order, and builds a readable log and a sequence diagram from that.
Agents do not message each other directly: each one returns an update to the shared
state, and the Coordinator reads it and decides the next step.
"""
import contextlib
import json
import sys
from pathlib import Path

from research_graph import initial_state

NAMES = {"coordinator": "Coordinator", "research": "Research", "analyzer": "Analyzer",
         "critic": "Critic", "writer": "Writer"}


class Tee:
    """Passes printed text through, and keeps it (for example [RETRY] lines)."""

    def __init__(self, real):
        self.real, self.text = real, ""

    def write(self, text):
        self.real.write(text)
        self.text += text
        return len(text)

    def flush(self):
        self.real.flush()

    def take(self):
        lines = [line.strip() for line in self.text.splitlines() if line.strip()]
        self.text = ""
        return lines


def short(text, limit=110):
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def received(agent, before):
    """What the agent was handed: the shared state, in a few words."""
    findings, claims = len(before["findings"]), len(before["claims"])
    if agent == "coordinator":
        last = before["last_agent"]
        if not last:
            return "the user's question"
        extra = f"; verdict: {before['verdict']}" if last == "critic" else ""
        return f"the result from the {NAMES[last]} (status: {before['status']}{extra})"
    if agent == "research":
        text = (f"{len(before['sub_questions'])} sub-questions, source scope: "
                f"{before['source_scope']}, {findings} finding(s) so far")
        return text + (f"; Critic feedback: {short(before['feedback'])}" if before["feedback"] else "")
    if agent == "analyzer":
        text = f"{findings} finding(s)"
        return text + (f"; Critic feedback: {short(before['feedback'])}"
                       if before["revision_count"] and before["feedback"] else "")
    if agent == "critic":
        return f"{claims} claim(s) and {findings} finding(s)"
    return (f"status: {before['status']}, {claims} claim(s), "
            f"{len(before['unsupported_claim_ids'])} rejected")


def returned(agent, update):
    """What the agent handed back: a list of short lines."""
    lines = []
    if agent == "coordinator":
        if "sub_questions" in update:
            lines.append(f"Plan: {len(update['sub_questions'])} sub-questions, "
                         f"source scope: {update.get('source_scope')}")
            lines += [f"  - {q}" for q in update["sub_questions"]]
        lines.append(f"Decision: next step is {update.get('next_step')}"
                     f" (status: {update.get('status', 'unchanged')})")
        if "revision_count" in update:
            lines.append(f"Revision number: {update['revision_count']}")
        note = [t for t in update.get("trace", []) if " - " in t]
        if note:
            lines.append("Reason: " + note[0].split(" - ", 1)[1])
    elif agent == "research":
        findings = update.get("findings", [])
        lines.append(f"{len(findings)} finding(s) in total")
        lines += [f"  - {f['evidence_id']} ({f['source_reference']}): {short(f['text'], 70)}"
                  for f in findings]
    elif agent == "analyzer":
        claims = update.get("claims", [])
        lines.append(f"{len(claims)} claim(s)")
        lines += [f"  - {c['claim_id']} {c['evidence_ids']}: {short(c['text'], 150)}" for c in claims]
    elif agent == "critic":
        lines.append(f"Verdict: {update.get('verdict')}; scores: {update.get('review_scores')}")
        lines.append(f"Rejected claims: {update.get('unsupported_claim_ids') or 'none'}")
        if update.get("feedback"):
            lines.append(f"Feedback: {short(update['feedback'], 300)}")
    elif agent == "writer":
        lines.append(f"Report written ({len(update.get('report', ''))} characters)")
    return lines


def run_and_record(graph, question):
    """Runs the graph and returns (final state, list of steps)."""
    steps, current, final = [], initial_state(question), None
    tee = Tee(sys.stdout)
    with contextlib.redirect_stdout(tee):
        for mode, chunk in graph.stream(current, {"recursion_limit": 40},
                                        stream_mode=["updates", "values"]):
            if mode == "values":
                current = final = chunk
                continue
            for agent, update in chunk.items():
                steps.append({
                    "step": len(steps) + 1, "agent": agent,
                    "received": received(agent, current),
                    "returned": returned(agent, update),
                    "errors": update.get("errors", []),
                    "notes": tee.take(),
                })
    return final, steps


def markdown(question, steps, final):
    out = ["# Multi-Agent Communication Log", "", f"**Question:** {question}", "",
           f"**Result:** status `{final['status']}`, {final['revision_count']} revision(s), "
           f"{len(steps)} steps.", "",
           "Agents do not message each other. Each step returns an update to the shared "
           "state, and the Coordinator reads it and decides who works next.", ""]
    for s in steps:
        out += [f"## Step {s['step']}: {NAMES[s['agent']]}", "",
                f"**Received:** {s['received']}", "", "**Returned:**", ""]
        out += [line if line.startswith("  ") else f"- {line}" for line in s["returned"]]
        if s["notes"]:
            out += ["", "**While working:**"] + [f"- {short(n, 200)}" for n in s["notes"]]
        if s["errors"]:
            out += ["", "**Errors recorded:**"] + [f"- {short(e, 250)}" for e in s["errors"]]
        out.append("")
    return "\n".join(out)


def clean(text, limit=75):
    """Mermaid messages cannot contain ; or #."""
    text = short(text, limit).replace(";", ",").replace("#", "").replace(":", " -")
    return text.replace("[", "").replace("]", "").replace("'", "")


def sequence(question, steps, final):
    scope = final["source_scope"]
    service = {"internal": "Day 17 RAG API", "web": "Web search", "both": "RAG API and web search"}.get(scope, "Search")
    lines = ["sequenceDiagram", "    autonumber", "    actor U as User",
             "    participant C as Coordinator", "    participant R as Research",
             "    participant A as Analyzer", "    participant K as Critic",
             "    participant W as Writer", "    participant S as " + service,
             "    participant G as Groq model", f"    U->>C: {clean(question)}"]
    letter = {"research": "R", "analyzer": "A", "critic": "K", "writer": "W"}
    for s in steps:
        agent, got = s["agent"], s["returned"]
        if agent == "coordinator":
            if got and got[0].startswith("Plan:"):
                lines += ["    C->>G: split the question into sub-questions",
                          f"    G-->>C: {clean(got[0].replace('Plan: ', ''))}"]
            nxt = next((g.split("next step is ")[1].split(" ")[0] for g in got if "next step is" in g), "end")
            if nxt == "end":
                lines.append(f"    C-->>U: {clean('final report, status ' + final['status'])}")
            else:
                task = {"research": "search for the sub-questions", "analyzer": "turn the findings into claims",
                        "critic": "check every claim", "writer": "write the report"}[nxt]
                revision = next((g for g in got if g.startswith("Revision number")), "")
                if revision:
                    task = f"revision {revision.split(': ')[1]} - {task}"
                lines.append(f"    C->>{letter[nxt]}: {clean(task)}")
        else:
            x = letter[agent]
            if agent == "research":
                lines += [f"    R->>S: search for each sub-question", "    S-->>R: matching passages"]
            else:
                lines += [f"    {x}->>G: ask the model", f"    G-->>{x}: answer"]
            if agent == "critic":
                verdict = got[0].split("Verdict: ")[1].split(";")[0]
                reply = f"verdict {verdict}, rejected {got[1].replace('Rejected claims: ', '')}"
            else:
                reply = got[0]
            lines.append(f"    {x}-->>C: {clean(reply)}")
    return "\n".join(lines)


def save(folder, question, final, steps):
    folder = Path(folder)
    (folder / "steps.json").write_text(json.dumps(steps, indent=2, ensure_ascii=False), encoding="utf-8")
    (folder / "communication_log.md").write_text(markdown(question, steps, final), encoding="utf-8")
    (folder / "sequence_diagram.md").write_text(
        "```mermaid\n" + sequence(question, steps, final) + "\n```\n", encoding="utf-8")


def offline_checks():
    from research_graph import Claim, build_graph

    def analyzer(state):
        print("[RETRY] Groq rate limit reached. Waiting 9.2 seconds (attempt 1/3)...")
        return {"claims": [Claim(claim_id="C1", text="Same wrong claim", evidence_ids=["E1"]),
                           Claim(claim_id="C2", text="A good claim", evidence_ids=["E1"])],
                "errors": ["analyzer: a test error"]}

    question = "Test question"
    final, steps = run_and_record(build_graph({"reviews": ["stuck"], "analyzer": analyzer}), question)
    assert [s["agent"] for s in steps] == [
        "coordinator", "research", "coordinator", "analyzer", "coordinator", "critic",
        "coordinator", "analyzer", "coordinator", "critic", "coordinator", "writer", "coordinator"]
    print("[PASS] every step is recorded in order, including each Coordinator decision")
    assert steps[0]["received"] == "the user's question"
    assert "Critic" in steps[6]["received"] or "critic" in steps[6]["received"].lower()
    assert steps[3]["received"] == "1 finding(s)", steps[3]["received"]
    print("[PASS] each step shows what the agent received from the shared state")
    assert any("[RETRY]" in n for n in steps[3]["notes"]) and steps[3]["errors"] == ["analyzer: a test error"]
    assert steps[2]["notes"] == []
    print("[PASS] retries and errors are attached to the step that produced them")
    text = markdown(question, steps, final)
    assert "## Step 13: Coordinator" in text and "did not fix" in text
    print("[PASS] the readable log is produced, including the no-progress reason")
    diagram = sequence(question, steps, final)
    assert diagram.startswith("sequenceDiagram") and ";" not in diagram.split("\n", 1)[1]
    assert diagram.count("C->>A") == 2 and "C-->>U" in diagram
    print("[PASS] the sequence diagram follows the steps and is valid Mermaid text")
    import tempfile
    folder = tempfile.mkdtemp()
    save(folder, question, final, steps)
    assert all((Path(folder) / n).is_file() for n in ("steps.json", "communication_log.md", "sequence_diagram.md"))
    print("[PASS] all three files are saved")
    return text, diagram


if __name__ == "__main__":
    offline_checks()
