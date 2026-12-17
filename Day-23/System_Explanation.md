# Day 23 – System Explanation

**Project:** LangGraph Multi-Agent Research Assistant  
**Assignment:** Multi-Agent System Implementation  
**Technology:** Python, LangGraph, Groq, Tavily (for permitted web research), Day 17 RAG API

## 1. Introduction

The Day-23 practical implements the Research Assistant multi-agent design developed in Day 22. The system accepts a research question, retrieves relevant evidence, converts that evidence into claims, checks the claims and produces a final report.

The implementation uses five specialist agents coordinated through LangGraph:

1. Coordinator
2. Research Agent
3. Analyzer
4. Critic
5. Writer

Each agent has a focused responsibility. LangGraph controls the execution order and conditional routing, while a shared `ResearchState` carries information between the agents.

## 2. System architecture

The Coordinator is the control point of the workflow. The normal forward path is:

**User → Coordinator → Research Agent → Analyzer → Critic → Writer → Final report**

After each specialist runs, control returns to the Coordinator. The Coordinator checks the updated state and selects the next node. If the Critic identifies a problem, the Coordinator can send the task back to Research or Analyzer instead of proceeding directly to the Writer.

The agents do not communicate through direct agent-to-agent messages. They exchange information by reading and updating the shared graph state.

## 3. Agent responsibilities

### 3.1 Coordinator

- Receives the user's original question.
- Breaks the question into focused sub-questions.
- Selects the source scope: `internal`, `web` or `both`.
- Reads the results returned by the other agents.
- Chooses the next agent using the graph's routing logic.
- Controls revision limits and determines the final workflow status.

### 3.2 Research Agent

- Receives the sub-questions and selected source scope.
- Retrieves relevant passages from the Day 17 RAG API for internal research.
- Uses Tavily when web research is permitted by the selected scope.
- Records findings with evidence IDs and source references.
- Returns retrieval errors where applicable rather than treating a service failure as proof that information does not exist.

### 3.3 Analyzer

- Receives the research findings and relevant sub-questions.
- Extracts concise, checkable factual claims from the passages.
- Associates each claim with the evidence IDs that support it.
- Uses Critic feedback when the workflow routes the task back for revision.

### 3.4 Critic

- Receives the claims and their supporting findings.
- Checks whether claims are supported by the cited evidence.
- Evaluates the analysis and records review scores.
- Returns a verdict, rejected claim IDs and feedback.

### 3.5 Writer

- Receives the question, findings, claims, Critic result and workflow status.
- Produces the final Markdown report using the claims that passed review.
- Includes source references and makes unanswered areas or limitations visible.

## 4. LangGraph integration

The workflow is implemented as a LangGraph state graph. The Coordinator is the entry point. The graph includes nodes for the Coordinator and the four specialist agents.

Each specialist node returns state updates. The Coordinator then uses conditional routing to choose the next node. The principal routing rules are:

| Condition | Coordinator's next action |
|---|---|
| Initial user request | Plan the task and route to Research |
| Research returns findings | Route to Analyzer |
| Research returns no usable findings | Stop with `insufficient_evidence` |
| Analyzer completes | Route to Critic |
| Critic returns `approved` | Route to Writer |
| Critic returns `weak_analysis` | Route back to Analyzer |
| Critic returns `missing_evidence` | Route back to Research |
| Revision limit is reached and supported claims remain | Route to Writer with `needs_manual_review` |
| Revision limit is reached and no supported claims remain | Stop with `insufficient_evidence` |
| Agent execution fails | Record the error and stop with `failed` |

The implementation limits the workflow to a maximum of two revision cycles and also uses a LangGraph recursion limit as an execution safeguard. It includes no-progress handling so that unchanged rejected claims do not cause an unproductive repeated loop.

## 5. Shared state management

A `ResearchState` TypedDict stores the information needed throughout a run. A fresh state is created for each user question.

| State field | Purpose |
|---|---|
| `question` | Original user question |
| `sub_questions` | Focused questions created by the Coordinator |
| `source_scope` | Permitted source types: `internal`, `web` or `both` |
| `findings` | Retrieved passages, evidence IDs and source references |
| `claims` | Analyzer-generated claims and supporting evidence IDs |
| `review_scores` | Critic scores for coverage, depth and coherence |
| `unsupported_claim_ids` | Claim IDs rejected by the Critic |
| `rejected_texts` | Previously rejected claim text used for no-progress detection |
| `verdict` | Critic's overall review verdict |
| `feedback` | Review feedback used to guide revisions |
| `last_agent` | Most recently executed agent |
| `next_step` | Coordinator's routing decision |
| `revision_count` | Number of revision cycles completed |
| `status` | Current workflow status |
| `report` | Final report or stop explanation |
| `errors` | Errors recorded during execution |
| `trace` | Ordered execution and routing record |

The `errors` and `trace` fields use list accumulation so that entries from successive nodes are retained. Evidence IDs and claim IDs make it possible to trace report statements back to retrieved source passages.

## 6. Error handling and workflow status

Agent execution uses guarded handling. When an agent raises an exception, the system records the failing agent and error in the shared state, adds a failure entry to the trace, sets the status to `failed`, and allows the Coordinator to stop the workflow.

Some retrieval and analysis operations also handle failures locally so that independent work can continue where appropriate. Source-scope restrictions are respected: an internal-only request does not use web search as an automatic fallback.

The workflow uses these statuses:

- `running` – the graph is executing.
- `approved` – the Critic's approval conditions were met and the Writer completed the report.
- `needs_manual_review` – supported claims remain, but review concerns could not be resolved within the revision policy.
- `insufficient_evidence` – no suitable supported claims are available for a report.
- `failed` – an agent or required operation failed and the workflow stopped.

## 7. Company project integration

The Research Agent connects the multi-agent workflow to the existing Day 17 RAG API. When the Coordinator selects `internal`, the Research Agent sends the sub-questions to the RAG API and uses the returned document passages as findings. The findings are assigned evidence IDs and retain source references for downstream analysis and review.

When the selected source scope allows web research, the Research Agent can use Tavily. The source scope controls which retrieval sources are permitted. The Day 17 RAG API runs as a separate service and must be available and configured for internal retrieval.

## 8. Observed end-to-end execution

The saved run `runs/20261217-180307/` demonstrates a complete execution.

**Question:** “What benefits does our employee handbook give full-time staff?”  
**Source scope:** `internal`  
**Findings:** 2  
**Claims:** 7  
**Critic verdict:** `approved`  
**Revisions:** 0  
**Final status:** `approved`  
**Recorded steps:** 9

The Coordinator created five sub-questions covering health insurance, retirement, paid time off, professional development and other perks. The Research Agent returned two findings from the employee handbook through the Day 17 RAG API. The Analyzer generated seven evidence-linked claims. The Critic approved the claims and rejected none. The Writer then generated the final report.

The Critic encountered a Groq rate-limit response during the run. A retry was performed, and processing continued successfully.

## 9. Result limitations

The generated report contained checked findings about medical, dental and vision insurance eligibility and vacation benefits. It had no checked finding for three sub-questions: retirement, professional development and other perks. The report stated these gaps explicitly and noted that the absence of a checked finding does not prove that the information is absent from the handbook.

The `approved` status means the Critic approved the claims it reviewed. It does not guarantee that all sub-questions were answered or that the language-model review is always correct. The report also notes that claims were checked by a language model, which can make mistakes.

## 10. Conclusion

The Day-23 implementation connects five specialist agents through a LangGraph workflow. The Coordinator plans and routes the task, Research retrieves evidence, Analyzer creates evidence-linked claims, Critic reviews those claims, and Writer produces the final report. Shared state supports communication and traceability, while conditional routing, revision limits and guarded error handling help the workflow respond to incomplete evidence and execution failures.

The saved run demonstrates the complete workflow and its integration with the Day 17 RAG API. It also shows why the system reports unanswered research areas instead of presenting missing evidence as a confirmed fact.
