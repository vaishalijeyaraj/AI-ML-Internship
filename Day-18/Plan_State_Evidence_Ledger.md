# 3. Plan, Execution State and Evidence Ledger

## Research plan

Each task contains:

| Field | Meaning |
|---|---|
| Task ID and objective | What the task must find out |
| Preferred tool | `web_search` or `rag_search`; only these two are allowed |
| Expected evidence | The type of finding that would answer the task |
| Completion / coverage check | A rule used to assess whether enough relevant evidence has been gathered |
| Dependencies | Tasks that must finish first; often none |
| Fallback | What to do if evidence is weak or a tool fails, such as query refinement or switching to the other tool |

The preferred tool can be changed to the other allowed tool if evidence is weak or the tool fails.

### Plan validation in code

Code rejects a plan if it:
- Uses an unknown tool.
- Exceeds four tasks.
- Lacks a completion check.
- Refers to a dependency that does not exist.
- Goes outside the user's research question.

The LLM gets one correction attempt. If the plan is still invalid, the system uses a safe single-task fallback or asks the user to reformulate the request.

## Controller-owned execution state

The controller stores and updates:

- Current task.
- Task status: `pending`, `running`, `complete`, `gap`, or `blocked`.
- Attempts used for each task.
- Total tool calls and remaining budget.
- Deadline.
- Stop reason.

The LLM cannot reset or override these values.

## Evidence ledger

Each evidence record stores:

| Field | Meaning |
|---|---|
| Finding ID | Unique reference used in report citations, e.g. `F3` |
| Task ID | Which research task it supports |
| Supported claim | Short statement the finding may support |
| Excerpt | Source text used as evidence |
| Source | URL, or document name and page |
| Source type and dates | Web/internal, retrieval date, publication date if known |
| Evidence level | Full-source content or snippet-level evidence |

The ledger is separate from the LLM's summaries so the report can be checked against stored material. A citation's existence does not by itself prove that a claim is true or supported.
