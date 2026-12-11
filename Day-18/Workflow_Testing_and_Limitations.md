# 6. Workflow, Expected Output, Testing and Limitations

## Workflow diagram

```mermaid
flowchart TD
    A[User research question] --> B[Validate and understand request]
    B --> C{Query clear and researchable?}
    C -- No --> D[Ask one clarifying question]
    D --> B
    C -- Yes --> E[LLM creates structured plan]
    E --> F[Code validates plan; controller initializes state and ledger]
    F --> G[Controller selects next eligible task]
    G --> H{Task available and budget remains?}
    H -- No --> M[Check overall coverage and stop reason]
    H -- Yes --> I[ReAct loop for current task]
    I --> J[Reason: choose preferred or fallback tool]
    J --> K[Act: controller validates, calls tool, counts call]
    K --> L[Observe: extract findings and store source-linked evidence]
    L --> N{Task evidence coverage met?}
    N -- Yes --> O[Mark task complete]
    N -- No and attempts remain --> I
    N -- No and attempts exhausted --> P[Mark task as gap]
    O --> G
    P --> G
    M --> Q[Draft report from evidence ledger]
    Q --> R[Check citation IDs and claim support]
    R --> S[Deliver report with sources, gaps, uncertainty, stop reason]
```

**Controller limits:** max 4 tasks; max 3 calls per task; max 12 calls per run; 15-second tool timeout; one retry per failed call; configured overall deadline. Limits are checked before calls. If the global budget or deadline is reached, no more tool calls are made and the agent proceeds to coverage/reporting.

## Expected report

- Topic and research tasks.
- Short summary.
- Findings under each task, each linked to sources.
- Source list (URL or document name and page).
- Gaps, weak evidence, and source disagreements.
- Short conclusion and stop reason.

## Design safeguards

- **Access control:** RAG search applies the user's document permissions.
- **Untrusted content:** retrieved text is data, not agent instructions.
- **Conflicting sources:** retain both views with dates and sources, then report the disagreement.
- **Logging:** record task, action, tool input, result summary, decision, and reason code.

## Test scenarios

| Scenario | Expected behavior |
|---|---|
| Clear question with public evidence | Valid plan, tool calls, source-linked findings, checked report |
| Vague query | Clarifying question or narrow stated assumption |
| Information only in internal documents | RAG used; document/page source retained |
| Search snippets only | Evidence labeled snippet-level; claims qualified |
| Irrelevant results | Refine query or switch tool, then mark gap if still weak |
| Tool timeout | One retry, failure logged, no crash |
| Invalid plan | Rejected and corrected once; safe fallback or user clarification |
| Sources disagree | Both views shown with dates and sources |
| Budget exhausted | Stop at limit and return partial report |
| Unsupported report claim | Claim qualified, removed, or flagged |

## Limitations

- The agent may retrieve wrong, outdated, or low-quality sources.
- LLM plan and support judgments can be inconsistent.
- Citation existence and claim-support checks do not prove truth.
- Search snippets may lack context.
- RAG quality depends on indexing and access controls.
- This is a design; behavior and quality must be measured through implementation and tests.

## Implementation sequence

1. Build wrappers for Web Search and the Day 17 RAG API, with source metadata.
2. Define the plan schema and implement code validation.
3. Implement controller state, task selection, budgets, deadlines, and stop reasons.
4. Build the ReAct tool loop and evidence ledger.
5. Add task coverage checks, report drafting, claim checks, and scenario tests.

## Conclusion

This design provides practical agent-engineering foundations through a validated plan, controller-owned execution, a bounded ReAct loop, source-linked evidence, coverage checks, and report verification. It stays intentionally small and is a design to implement and test—not a claim of measured performance.
