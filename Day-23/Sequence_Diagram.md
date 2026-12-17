# Day 23 – Multi-Agent Sequence Diagram

**Project:** LangGraph Multi-Agent Research Assistant  
**Assignment:** Multi-Agent System Implementation

## 1. Sequence diagram

The diagram below represents the saved end-to-end execution in `runs/20261217-180307/`. It shows the user request, Coordinator routing, specialist-agent execution, calls to external services and the final report.

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant C as Coordinator
    participant R as Research Agent
    participant A as Analyzer
    participant K as Critic
    participant W as Writer
    participant S as Day 17 RAG API
    participant G as Groq Model

    U->>C: Employee handbook benefits question
    C->>G: Break question into sub-questions
    G-->>C: Five sub-questions; internal source scope
    C->>R: Research the sub-questions
    R->>S: Retrieve internal passages
    S-->>R: Matching handbook passages
    R-->>C: Two findings (E1 and E2)
    C->>A: Analyze findings
    A->>G: Generate evidence-linked claims
    G-->>A: Claim content
    A-->>C: Seven claims (C1–C7)
    C->>K: Review claims against evidence
    K->>G: Evaluate support and quality
    G-->>K: Review result
    K-->>C: Approved; no rejected claims
    Note over K,G: A rate-limit retry occurred; processing continued.
    C->>W: Write report from approved claims
    W->>G: Generate final report
    G-->>W: Report content
    W-->>C: Completed Markdown report
    C-->>U: Final report; status approved
```

## 2. Sequence explanation

1. **User → Coordinator:** The user submits a question about employee benefits in the handbook.
2. **Coordinator → Groq model:** The Coordinator creates five focused sub-questions and selects the internal source scope.
3. **Coordinator → Research Agent:** The Research Agent receives the sub-questions and source scope.
4. **Research Agent → Day 17 RAG API:** The Research Agent retrieves relevant internal handbook passages. Two findings are returned and identified as E1 and E2.
5. **Coordinator → Analyzer:** The Analyzer receives the findings and generates seven claims, each associated with supporting evidence IDs.
6. **Coordinator → Critic:** The Critic checks the claims against the retrieved evidence. It returns an approved verdict and no rejected claims.
7. **Coordinator → Writer:** Because the Critic approved the claims, the Coordinator routes the state to the Writer.
8. **Writer → Coordinator:** The Writer produces the Markdown report and returns it through the shared state.
9. **Coordinator → User:** The Coordinator ends the graph and the report is available as the result.

## 3. Communication and state note

The arrows between the Coordinator and specialist agents represent LangGraph control flow and shared-state updates. They do not mean that agents open direct conversations with one another. Each agent reads the current `ResearchState`, returns its updates, and then the Coordinator decides what happens next.

## 4. Observed execution summary

| Item | Observed value |
|---|---|
| User question | What benefits does our employee handbook give full-time staff? |
| Source scope | `internal` |
| Findings retrieved | 2 (E1 and E2) |
| Claims generated | 7 (C1–C7) |
| Critic verdict | `approved` |
| Rejected claims | 0 |
| Revision count | 0 |
| Final workflow status | `approved` |
| Recorded graph steps | 9 |

**Coverage note:** The final report had no checked finding for retirement, professional development or other perks. The approved status refers to the claims reviewed by the Critic and should not be interpreted as complete coverage of all five sub-questions.
