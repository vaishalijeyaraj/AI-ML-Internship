# Day 23 – Agent Communication Flow Document

**Project:** LangGraph Multi-Agent Research Assistant  
**Assignment:** Multi-Agent System Implementation  
**Implementation:** Python, LangGraph, shared `ResearchState`, specialist agents

## 1. Purpose

This document explains how information moves through the implemented multi-agent Research Assistant, from the user's question to the final research report. The workflow uses five specialist agents: Coordinator, Research Agent, Analyzer, Critic, and Writer.

## 2. Communication approach

The agents communicate through a shared LangGraph state rather than sending direct messages to one another. The shared state is represented by `ResearchState`.

The communication cycle is:

1. LangGraph invokes the selected agent with the current state.
2. The agent reads the fields needed for its task.
3. The agent performs its assigned work and returns state updates.
4. LangGraph applies those updates to the shared state.
5. Control returns to the Coordinator.
6. The Coordinator selects the next agent or ends the workflow based on the updated state.

This design keeps each agent's responsibility separate and makes the flow traceable.

## 3. Agents and the information they exchange

| Agent | Information received | Information added or updated in shared state |
|---|---|---|
| Coordinator | User question and current workflow state | Sub-questions, source scope, next-step decision, status and revision information |
| Research Agent | Sub-questions, source scope, existing findings and relevant feedback | Evidence findings with evidence IDs and source references; retrieval errors where applicable |
| Analyzer | Sub-questions, findings and relevant review feedback | Structured claims linked to evidence IDs |
| Critic | Claims, supporting findings and sub-questions | Review verdict, scores, rejected claim IDs and feedback |
| Writer | User question, findings, claims, review outcome and workflow status | Final Markdown report, including source references and limitations |

## 4. End-to-end observed communication

The following interaction is taken from the saved execution at `runs/20261217-180307/`.

**User question:** “What benefits does our employee handbook give full-time staff?”  
**Source scope:** `internal`  
**Final workflow status:** `approved`  
**Revision count:** `0`  
**Recorded steps:** `9`

| Step | Agent | Information received | Action and information returned |
|---:|---|---|---|
| 1 | Coordinator | The user's question | Created five sub-questions covering health insurance, retirement, paid time off, professional development and other perks. Selected the `internal` source scope and routed to Research. |
| 2 | Research Agent | Five sub-questions and `internal` source scope | Queried the Day 17 RAG API and returned two findings: E1 from `public_counsel_employee_handbook_RAG.txt`, chunk 40, and E2 from the same document, chunk 30. |
| 3 | Coordinator | Research results and updated state | Routed the workflow to Analyzer. |
| 4 | Analyzer | Two evidence findings | Produced seven claims, C1–C7, linked to E1 or E2. The claims covered medical, dental and vision plan eligibility, vacation eligibility, accrual, the waiting period and approval requirements. |
| 5 | Coordinator | Analyzer's seven claims | Routed the workflow to Critic. |
| 6 | Critic | Seven claims and two evidence findings | Returned an `approved` verdict, with coverage, depth and coherence scores of 10. No claims were rejected. A Groq rate-limit retry occurred and the operation continued successfully. |
| 7 | Coordinator | Critic's approved verdict | Set the next step to Writer and the workflow status to `approved`. |
| 8 | Writer | Approved status, seven claims and no rejected claims | Generated the final Markdown report (2,252 characters). |
| 9 | Coordinator | Writer's completed report | Selected `end`; the workflow finished with status `approved`. |

## 5. Information traceability

Evidence and claims are connected through identifiers:

- Findings receive evidence IDs, such as `E1` and `E2`.
- Analyzer claims receive claim IDs, such as `C1` through `C7`.
- Each claim records the evidence IDs used to support it.
- The Critic checks claims against the associated findings.
- The Writer uses the checked claims and source references when producing the report.

This provides a trace from a report statement back to the retrieved document passage.

## 6. Observed result and limitations

The saved execution completed with status `approved`, zero revisions, and no recorded final errors. The generated report contained checked findings about health insurance and vacation benefits.

However, three of the five sub-questions had no checked finding: retirement, professional development and other perks. The report explicitly stated that no checked finding was available for those questions. This does not prove that the handbook contains no such benefits. The run's `approved` status means the Critic approved the claims it reviewed; it does not mean every sub-question was answered or that a language-model review is infallible.

## 7. Conclusion

The communication flow demonstrates the implemented multi-agent process: the Coordinator plans and routes the task, Research retrieves evidence, Analyzer creates evidence-linked claims, Critic reviews those claims, and Writer generates the report. Shared state carries the information between agents, while the Coordinator controls the sequence and completion of the workflow.
