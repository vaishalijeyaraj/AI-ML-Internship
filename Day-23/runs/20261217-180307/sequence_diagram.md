```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant C as Coordinator
    participant R as Research
    participant A as Analyzer
    participant K as Critic
    participant W as Writer
    participant S as Day 17 RAG API
    participant G as Groq model
    U->>C: What benefits does our employee handbook give full-time staff?
    C->>G: split the question into sub-questions
    G-->>C: 5 sub-questions, source scope - internal
    C->>R: search for the sub-questions
    R->>S: search for each sub-question
    S-->>R: matching passages
    R-->>C: 2 finding(s) in total
    C->>A: turn the findings into claims
    A->>G: ask the model
    G-->>A: answer
    A-->>C: 7 claim(s)
    C->>K: check every claim
    K->>G: ask the model
    G-->>K: answer
    K-->>C: verdict approved, rejected none
    C->>W: write the report
    W->>G: ask the model
    G-->>W: answer
    W-->>C: Report written (2252 characters)
    C-->>U: final report, status approved
```
