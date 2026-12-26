# Architecture

## Components
```mermaid
flowchart LR
  U[Browser] --> S[Research service :8001]
  S --> G[LangGraph workflow]
  G --> L[Groq LLM]
  G --> T[Tavily web search]
  G --> R[RAG API :8000]
  S -->|upload, list, delete| R
  R --> C[(Chroma store)]
  R -->|normal /ask only| L
```

## Agent workflow
The Coordinator code decides the next step after every agent, using a shared state.
```mermaid
flowchart TD
  P[Coordinator plans sub-questions and source scope] --> Re[Research]
  Re --> A[Analyzer]
  A --> Cr[Critic]
  Cr -->|weak analysis| A
  Cr -->|missing evidence| Re
  Cr -->|approved, limit reached or no progress| W[Writer]
  W --> E[Report]
```

| Agent | Input | Output |
|---|---|---|
| Coordinator | Question | Sub-questions; scope: internal, web or both |
| Research | Sub-questions | Findings: text, source type, reference, title |
| Analyzer | Findings | Claims with evidence IDs, up to 4 per sub-question |
| Critic | Claims and evidence | Verdict, scores, rejected claims, gaps |
| Writer | Supported claims | Report with summary, findings, limitations, sources |

## Document flow
```mermaid
flowchart LR
  U[Upload in browser] --> S[Research service :8001]
  S --> R[Day-17 RAG API :8000]
  R --> K[Validate, extract, chunk, embed]
  K --> C[(Chroma)]
  A[Research Agent] -->|question| R
  C -->|closest chunks, via RAG API| A
```
Upload, validate, extract text, split into 1,000-character chunks with 10% overlap, embed with
MiniLM, store in Chroma (cosine distance). For research, the question is embedded and the closest
chunks are returned. `retrieve_only` skips the LLM; `include_continuation` adds up to 400
characters of following text.

## Web search
Up to 5 Tavily results per search. A model scores relevance from 0 to 10; up to 3 passages
scoring 7 or more are kept.

## Safeguards
- The Critic must find a supporting quote in the cited evidence.
- It sees each source's type, title and reference.
- A code check rejects broad words such as "private industry" when the source does not use them.
- At most 2 revisions; they stop early if the same problems repeat.
- The Writer copies checked claims; the model only chooses which go in the summary.
- Unresolved problems give `needs_manual_review`.

## Progress and errors
`POST /jobs` starts a background thread and returns an ID. The page asks for status every 1.5
seconds. Each agent records when it starts and ends. Rate limits are retried; failures are shown
on the page.
