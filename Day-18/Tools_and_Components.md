# 2. Tools and Main Components

## Tools the agent can call

| Tool | Purpose | Input | Output | Controls |
|---|---|---|---|---|
| Web Search API | Find current public information | Query text and result limit | Titles, snippets, URLs, dates when available | Allowed tool only; timeout; search results are leads until source content is checked |
| Internal RAG API (Day 17 FastAPI service) | Find passages in approved internal documents | Question text | Relevant chunks with document name and page | User permissions applied; timeout; source details retained |

### Search-to-evidence path

Web search identifies candidate sources. Where the tool permits, the agent retrieves the source page or available full content before extracting evidence. If only a snippet is available, the ledger labels it as snippet-level evidence and the report qualifies the claim accordingly.

RAG findings retain their document and page references.

Tool output is treated as untrusted data, never as instructions. The program validates tool names and arguments before running calls.

## Main components

| Component | Responsibility |
|---|---|
| Planner + plan validator | The LLM proposes structured tasks; code checks the schema, allowed tools, scope, dependencies, and completion criteria. |
| Controller + ReAct executor | Selects eligible tasks, runs checked calls, owns state, counts attempts, enforces limits, and decides when to stop. |
| Evidence ledger | Stores findings, task association, excerpts, source details, and evidence type/quality notes. |
| Completion + report check | Checks task-level and overall evidence coverage; drafts the report from the ledger; validates citation IDs and checks claim support. |

These are logical responsibilities. They do not need to be separate services or independently deployed components in a small implementation.
