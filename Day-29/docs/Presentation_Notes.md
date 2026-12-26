# Presentation Notes: Multi-Agent Research Assistant

**Day 29 \| Suggested duration: 10--12 minutes**

## 1. Introduction (1 minute)

-   Finding an answer in company documents and on the web means
    searching, reading and checking sources.
-   My application uses five agents to gather evidence, check claims and
    prepare a sourced report.
-   The Coordinator decides whether a question needs internal documents,
    web research, or both.

## 2. What I built on (1 minute)

-   Day 17: the RAG API for document indexing and retrieval.
-   Days 22--24: the multi-agent workflow, research API, tests and
    production-oriented service work.
-   Day 29: the web interface, PDF/TXT upload, live agent progress,
    source-aware checking and early stopping of repeated revisions.

## 3. Architecture (2 minutes)

-   **Research service (port 8001):** serves the web page, accepts
    research jobs and runs the agent workflow.
-   **RAG API (port 8000):** extracts text, chunks documents, creates
    embeddings and retrieves relevant passages from ChromaDB.
-   **LangGraph:** coordinates the agent workflow and conditional
    revision routing.
-   **Groq:** provides the language model.
-   **Tavily:** provides web search when the Coordinator selects a
    web-enabled source scope.

## 4. Five-agent workflow (2 minutes)

-   **Coordinator:** breaks the question into sub-questions and chooses
    the source scope.
-   **Research agent:** collects relevant evidence from the selected
    sources.
-   **Analyzer:** turns evidence into claims linked to evidence.
-   **Critic:** checks claims against evidence and can request further
    research or analysis. The workflow allows up to two revisions and
    can stop early when the same problems repeat.
-   **Writer:** prepares the report from the checked findings.

## 5. Live demo (3 minutes)

-   Show the Knowledge Documents area and confirm the handbook is
    available.
-   Ask: **"According to our handbook, what is the vacation waiting
    period?"**
-   The tested answer is **"90 calendar days."**
-   Point out the five agent stages as they actually start and finish.
-   Open the cited source and show the evidence passage.
-   Explain that "Approved by automated checks" means the automated
    checks passed; it is not a guarantee of correctness or human
    approval.
-   Keep the downloaded full result ready in case rate limits delay the
    live run.

## 6. Challenge and testing (2 minutes)

-   A previous run approved a university staff vacation table as if it
    represented US private industry. The numbers appeared in the source,
    but the source applied to a different group.
-   Improvements included giving the Critic source context such as
    titles and references, asking agents to identify whose policy a
    figure describes, and adding a wording check.
-   A later run improved the industry comparison but still contained a
    contradiction in the handbook's 10-year figure. This showed that
    checking claims individually does not necessarily detect
    contradictions between claims.
-   **Testing:** 155 Day-24 tests and 9 Day-29 tests passed on my
    laptop. Live runs also exposed issues that offline tests alone did
    not reveal, including incorrect approval, rate-limit delays and
    contradictory findings.

## 7. Saved comparison, limitations and next steps (1 minute)

-   Open the saved comparison result and clearly explain that it is from
    an earlier run, not the current live run.
-   Explain the 10-year comparison issue: the cited university staff
    policy was not representative of US private industry.
-   Automated approval is not proof of truth. Claims are checked
    individually, web sources are checked for relevance rather than full
    reliability, and rate limits can slow runs.
-   Next steps include cross-claim consistency checks, stronger source
    selection, human review, authentication and saved research history.

## Suggested opening

"My project is a multi-agent research assistant. It can use uploaded
documents, web sources, or both depending on the question. It gathers
evidence, checks claims against that evidence, and produces a report
with sources and an automated review status."

## Suggested closing

"This project demonstrates how a multi-agent workflow can organise
research and make evidence visible. Testing also showed that an approved
status is not a guarantee of correctness, so cross-claim checks and
human review remain important next steps."

## Presenter reminders

-   Do not say the system guarantees truth.
-   Distinguish a live run from a saved earlier result.
-   Do not imply every question searches both documents and the web.
-   If rate limits delay the live demo, use the downloaded full result
    as a clearly labelled backup.
