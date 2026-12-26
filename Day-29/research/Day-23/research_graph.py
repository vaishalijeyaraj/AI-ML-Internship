"""The multi-agent graph. Agents not passed in are DUMMIES.

Run:  python research_graph.py   (route tests only, no API calls)
"""
from operator import add
from typing import Annotated, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

MAX_REVISIONS = 2
PASS_MARK = 7
SOURCE_SCOPES = ("internal", "web", "both")


# ---------- Shared state ----------
class Finding(TypedDict):
    evidence_id: str
    sub_question: str
    text: str
    source_type: Literal["web", "internal"]
    source_reference: str
    source_title: str


class Claim(TypedDict):
    claim_id: str
    text: str
    evidence_ids: list[str]


class ResearchState(TypedDict):
    question: str
    sub_questions: list[str]
    source_scope: str
    findings: list[Finding]
    claims: list[Claim]
    review_scores: dict[str, int]
    unsupported_claim_ids: list[str]
    rejected_texts: list[str]  # rejected claims from the last Critic review
    gap_questions: list[str]  # unanswered in the latest Critic review
    previous_gaps: list[str]  # unanswered in the review before it
    verdict: str
    feedback: str
    last_agent: str
    next_step: str
    revision_count: int
    status: str
    report: str
    errors: Annotated[list[str], add]  # add = append, don't overwrite
    trace: Annotated[list[str], add]


def initial_state(question: str) -> ResearchState:
    """A fresh state for every question, so nothing leaks between runs."""
    return ResearchState(
        question=question, sub_questions=[], source_scope="", findings=[], claims=[],
        review_scores={}, unsupported_claim_ids=[], rejected_texts=[], gap_questions=[], previous_gaps=[], verdict="", feedback="",
        last_agent="", next_step="", revision_count=0, status="running",
        report="", errors=[], trace=[],
    )


# ---------- Rules applied in plain Python ----------
def decide_verdict(claims, scores, unsupported_ids, problem) -> str:
    """Approve only if there are claims, all scores pass and all are supported."""
    scores_pass = all(
        scores.get(name, 0) >= PASS_MARK for name in ("coverage", "depth", "coherence")
    )
    if claims and scores_pass and not unsupported_ids:
        return "approved"
    return problem if problem == "weak_analysis" else "missing_evidence"


def supported_claims(state: ResearchState) -> list[Claim]:
    return [c for c in state["claims"] if c["claim_id"] not in state["unsupported_claim_ids"]]


def dummy_plan(question: str) -> dict:
    return {
        "sub_questions": ["Sub-question 1", "Sub-question 2", "Sub-question 3"],
        "source_scope": "web",
    }


def rejected_texts(state: ResearchState) -> list[str]:
    """The rejected claims' wording, so a repeated claim can be recognised."""
    return sorted(
        " ".join(c["text"].lower().split())
        for c in state["claims"] if c["claim_id"] in state["unsupported_claim_ids"]
    )


def coordinator(state: ResearchState, planner=dummy_plan) -> dict:
    """Looks at who ran last and decides who runs next."""
    last = state["last_agent"]
    update: dict = {}
    note = ""

    def stop(status: str, message: str):
        update.update(next_step="end", status=status, report=message)

    if state["status"] == "failed":
        stop("failed", "The run stopped because an agent failed. See errors.")
    elif last == "":
        plan = planner(state["question"])
        if plan["source_scope"] not in SOURCE_SCOPES:
            raise ValueError(f"invalid source_scope: {plan['source_scope']!r}")
        update.update(plan)
        update["next_step"] = "research"
    elif last == "research":
        if state["findings"]:
            update["next_step"] = "analyzer"
        else:
            stop("insufficient_evidence", "Insufficient evidence: research found nothing usable.")
    elif last == "analyzer":
        update["next_step"] = "critic"
    elif last == "critic":
        rejected = rejected_texts(state)
        gaps = state["gap_questions"]
        # Same rejected claims AND same unanswered questions as last time:
        # another revision is unlikely to change anything.
        no_progress = (bool(rejected or gaps) and rejected == state["rejected_texts"]
                       and gaps == state["previous_gaps"])
        update["previous_gaps"] = gaps
        update["rejected_texts"] = rejected
        if state["verdict"] == "approved":
            update.update(next_step="writer", status="approved")
        elif state["revision_count"] < MAX_REVISIONS and not no_progress:
            update["revision_count"] = state["revision_count"] + 1
            update["next_step"] = (
                "analyzer" if state["verdict"] == "weak_analysis" else "research"
            )
        elif supported_claims(state):
            update.update(next_step="writer", status="needs_manual_review")
            note = " - the revision did not fix the open problems" if no_progress else ""
        else:
            stop("insufficient_evidence", "Insufficient evidence: no claim could be supported.")
    elif last == "writer":
        update["next_step"] = "end"

    next_step = update["next_step"]
    status = update.get("status", state["status"])
    update["trace"] = [f"coordinator -> {next_step} ({status}){note}"]
    return update


# ---------- Error handling shared by all agents ----------
def guarded(name: str, agent):
    """Turn a crash inside an agent into a recorded failure."""
    def node(state: ResearchState) -> dict:
        try:
            update = agent(state)
            update.setdefault("trace", [name])
        except Exception as error:
            update = {
                "status": "failed",
                "errors": [f"{name}: {type(error).__name__}: {error}"],
                "trace": [f"{name} FAILED"],
            }
            if name == "coordinator":
                update.update(next_step="end", report="Planning failed. See errors.")
        if name != "coordinator":
            update["last_agent"] = name
        return update
    return node


# ---------- Dummy agents ----------
def build_graph(scenario: dict | None = None):
    """scenario controls the dummy behaviour, so each route can be forced.

    reviews:     Critic judgments in order, each "ok", "missing_evidence",
                 "weak_analysis" or "nothing_supported" (the last one repeats)
    no_evidence: Research finds nothing
    fail:        name of the agent that raises an error
    """
    scenario = scenario or {}
    reviews = scenario.get("reviews", ["ok"])

    def maybe_fail(name):
        if scenario.get("fail") == name:
            raise RuntimeError("forced test error")

    def plan_and_route(state):
        if state["last_agent"] == "":
            maybe_fail("coordinator")
        return coordinator(state, scenario.get("planner", dummy_plan))

    def research(state):
        maybe_fail("research")
        if "research" in scenario:  # the real Research Agent
            return scenario["research"](state)
        if scenario.get("no_evidence"):
            return {"findings": []}
        number = len(state["findings"]) + 1
        text = f"Dummy evidence {number}"
        if state["feedback"]:
            text += f" (searched using feedback: {state['feedback']})"
        finding = Finding(
            evidence_id=f"E{number}", sub_question=state["sub_questions"][0], text=text,
            source_type="web", source_reference=f"https://example.com/{number}",
        )
        return {"findings": state["findings"] + [finding]}

    def analyzer(state):
        maybe_fail("analyzer")
        if "analyzer" in scenario:  # the real Analyzer
            return scenario["analyzer"](state)
        claims = [
            Claim(claim_id=f"C{i}", text=f"Claim based on {f['evidence_id']}",
                  evidence_ids=[f["evidence_id"]])
            for i, f in enumerate(state["findings"], 1)
        ]
        return {"claims": claims}

    def critic(state):
        maybe_fail("critic")
        if "critic" in scenario:  # the real Critic
            return scenario["critic"](state)
        done = state["trace"].count("critic")
        judgment = reviews[min(done, len(reviews) - 1)]

        scores = {"coverage": 8, "depth": 8, "coherence": 8}
        unsupported, feedback = [], ""
        if judgment == "missing_evidence":
            scores["coverage"] = 5
            feedback = "Sub-question 2 has no evidence"
        elif judgment == "weak_analysis":
            scores["depth"] = 5
            feedback = "Compare the sources"
        elif judgment == "nothing_supported":
            unsupported = [c["claim_id"] for c in state["claims"]]
            feedback = "No claim matches its evidence"
        elif judgment == "stuck":  # one claim stays wrong however often it is revised
            unsupported = [state["claims"][0]["claim_id"]]
            feedback = "C1 is wrong"

        return {
            "review_scores": scores,
            "unsupported_claim_ids": unsupported,
            "feedback": feedback,
            "verdict": decide_verdict(
                state["claims"], scores, unsupported,
                "weak_analysis" if judgment == "stuck" else judgment),
        }

    def writer(state):
        maybe_fail("writer")
        if "writer" in scenario:  # the real Writer
            return scenario["writer"](state)
        references = {f["evidence_id"]: f["source_reference"] for f in state["findings"]}
        lines = [
            f"- {c['text']} [{', '.join(references[i] for i in c['evidence_ids'])}]"
            for c in supported_claims(state)
        ]
        if state["status"] == "needs_manual_review":
            lines.append(f"Limitations: {state['feedback']}")
        return {"report": "\n".join(lines)}

    graph = StateGraph(ResearchState)
    graph.add_node("coordinator", guarded("coordinator", plan_and_route))
    workers = {"research": research, "analyzer": analyzer, "critic": critic, "writer": writer}
    for name, agent in workers.items():
        graph.add_node(name, guarded(name, agent))
        graph.add_edge(name, "coordinator")  # every agent hands control back

    graph.add_edge(START, "coordinator")
    graph.add_conditional_edges(
        "coordinator",
        lambda state: state["next_step"],
        {**{name: name for name in workers}, "end": END},
    )
    return graph.compile()


def run(scenario: dict | None = None, question: str = "Test question") -> ResearchState:
    # The longest route takes 21 steps, so set the step limit explicitly.
    return build_graph(scenario).invoke(initial_state(question), {"recursion_limit": 40})


# ---------- Route tests ----------
def agents_run(state) -> list[str]:
    return [step for step in state["trace"] if not step.startswith("coordinator")]


def check(label, scenario, status, path=None, revisions=None):
    result = run(scenario)
    assert result["status"] == status, f"{label}: status {result['status']}"
    if path is not None:
        assert agents_run(result) == path.split(), f"{label}: path {agents_run(result)}"
    if revisions is not None:
        assert result["revision_count"] == revisions, f"{label}: {result['revision_count']}"
    print(f"[PASS] {label}: {status} | {' > '.join(agents_run(result))}")
    return result


def run_tests():
    check("Straight path", {}, "approved", "research analyzer critic writer", 0)
    result = check(
        "Missing evidence", {"reviews": ["missing_evidence", "ok"]}, "approved",
        "research analyzer critic research analyzer critic writer", 1,
    )
    assert "using feedback" in result["findings"][-1]["text"], "feedback was not used"
    check(
        "Weak analysis", {"reviews": ["weak_analysis", "ok"]}, "approved",
        "research analyzer critic analyzer critic writer", 1,
    )
    result = check(
        "Revision limit", {"reviews": ["missing_evidence"]}, "needs_manual_review",
        revisions=MAX_REVISIONS,
    )
    assert "Limitations" in result["report"], "limitations missing"
    result = check(
        "Nothing supported", {"reviews": ["nothing_supported"]}, "insufficient_evidence",
        revisions=MAX_REVISIONS,
    )
    assert "writer" not in agents_run(result), "writer should not run"
    check("No evidence", {"no_evidence": True}, "insufficient_evidence", "research")

    def repeats_one_wrong_claim(state):
        claims = [
            Claim(claim_id="C1", text="Same wrong claim", evidence_ids=["E1"]),
            Claim(claim_id="C2", text="A good claim", evidence_ids=["E1"]),
        ]
        return {"claims": claims}

    result = check(
        "No progress stops early",
        {"reviews": ["stuck"], "analyzer": repeats_one_wrong_claim},
        "needs_manual_review", "research analyzer critic analyzer critic writer", 1,
    )
    assert "did not fix" in " ".join(result["trace"]), "no-progress note missing"
    assert "Same wrong claim" not in result["report"].split("Limitations")[0]
    for name in ("coordinator", "research", "analyzer", "critic", "writer"):
        result = check(f"{name} fails", {"fail": name}, "failed")
        assert result["errors"], "error was not recorded"

    first = run({"reviews": ["missing_evidence"]})
    second = run()
    assert first["revision_count"] == MAX_REVISIONS and second["revision_count"] == 0
    assert len(second["findings"]) == 1 and not second["errors"]
    print("[PASS] Second run starts with clean state")


if __name__ == "__main__":
    run_tests()
    print("\nWorkflow diagram (Mermaid):\n")
    print(build_graph().get_graph().draw_mermaid())
