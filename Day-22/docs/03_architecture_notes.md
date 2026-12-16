# Day 22 --- Multi-Agent System Architecture Notes

**Project:** LangGraph Multi-Agent Research Assistant\
**Implementation approach:** Python specialist agents orchestrated
through LangGraph\
**Primary objective:** Answer a research question using retrieved
evidence, validate claims, and produce a traceable report.

## 1. System overview

The system uses a coordinator-led multi-agent architecture. Instead of
asking one model to perform the entire task, the work is divided among
specialist agents:

1.  Coordinator --- plans the research task and selects the source
    scope.
2.  Research --- retrieves and ranks evidence.
3.  Analyzer --- converts evidence into factual claims.
4.  Critic --- checks claims against their cited evidence.
5.  Writer --- creates the final report from checked claims.

LangGraph manages the shared state, execution order, conditional
routing, revision loop, and failure handling.

## 2. High-level architecture

``` mermaid
flowchart LR
    USER[User question] --> COORD[Coordinator]
    COORD --> STATE[(Shared Research State)]
    STATE --> RESEARCH[Research Agent]
    RESEARCH --> STATE
    STATE --> ANALYZER[Analyzer Agent]
    ANALYZER --> STATE
    STATE --> CRITIC[Critic Agent]
    CRITIC --> STATE
    STATE --> ROUTER{Coordinator routing}
    ROUTER -->|Approved / manual review| WRITER[Writer Agent]
    ROUTER -->|Weak analysis| ANALYZER
    ROUTER -->|Missing evidence| RESEARCH
    WRITER --> REPORT[Markdown report]
```

## 3. Agent responsibilities and data flow

### 3.1 Coordinator Agent

-   Receives the original research question.
-   Creates focused sub-questions.
-   Selects a source scope: `internal`, `web`, or `both`.
-   Uses the available internal document listing when planning internal
    research.
-   Supplies the plan to the graph for execution.

### 3.2 Research Agent

-   Executes searches only within the selected source scope.
-   Internal search calls the RAG API and uses the returned source
    chunks rather than relying on the API-generated answer.
-   Web search uses Tavily.
-   Scores passages for relevance and retains the highest-scoring
    results.
-   Assigns evidence IDs and records source type and source reference.
-   During a missing-evidence revision, creates new search queries using
    Critic feedback.
-   Records individual search failures without automatically treating an
    outage as proof that no evidence exists.

### 3.3 Analyzer Agent

-   Processes each sub-question using its associated findings.
-   Produces checkable claims with evidence IDs.
-   Validates that every cited evidence ID exists in the findings.
-   Retries once when the returned claims contain invalid IDs or no
    usable claims.
-   Records a failure for one sub-question without necessarily stopping
    analysis of the remaining sub-questions.
-   Receives Critic feedback and previous claims during revision.

### 3.4 Critic Agent

-   Reviews claims only against the evidence IDs cited by each claim.
-   Checks whether the claim preserves the source's employee groups,
    conditions, numbers, and time references.
-   Requests a short supporting quote for each claim.
-   Uses Python validation to confirm that the returned quote occurs in
    the cited evidence.
-   Marks claims as unsupported when they are rejected, not checked, or
    supported by a quote that cannot be found in the cited evidence.
-   Scores coverage, depth, and coherence from 0 to 10.
-   Produces a verdict and feedback for the Coordinator.

### 3.5 Writer Agent

-   Filters out claims rejected by the Critic.
-   Uses checked claims to construct the report.
-   Includes a summary, detailed findings by sub-question, limitations,
    and source references.
-   States when a question has no checked finding.
-   Marks reports requiring human attention as `needs_manual_review`.

## 4. Shared state

The graph uses a shared `ResearchState` (TypedDict) to pass information
between agents.

  -----------------------------------------------------------------------
  Field                               Purpose
  ----------------------------------- -----------------------------------
  `question`                          Original user research question.

  `sub_questions`                     Focused questions created by the
                                      Coordinator.

  `source_scope`                      Permitted source types: `internal`,
                                      `web`, or `both`.

  `findings`                          Retrieved evidence passages with
                                      IDs and source references.

  `claims`                            Analyzer-generated claims with
                                      cited evidence IDs.

  `review_scores`                     Critic scores for coverage, depth,
                                      and coherence.

  `unsupported_claim_ids`             Claim IDs rejected by the Critic.

  `verdict`                           Critic's overall review verdict.

  `feedback`                          Explanation of problems to guide
                                      revision.

  `last_agent`                        Most recently executed agent.

  `next_step`                         Routing decision used by the
                                      Coordinator.

  `revision_count`                    Number of revision cycles
                                      completed.

  `status`                            Current workflow status.

  `report`                            Generated Markdown report.

  `errors`                            Errors collected during execution.

  `trace`                             Ordered execution and routing
                                      trace.
  -----------------------------------------------------------------------

The `errors` and `trace` fields use list-accumulation reducers so that
entries from successive graph nodes are retained.

## 5. Conditional routing and revision control

The Coordinator examines the latest agent result and chooses the next
node.

-   Initial execution: plan → research.
-   After Research: route to Analyzer when findings exist; otherwise
    stop with insufficient evidence.
-   After Analyzer: route to Critic.
-   After Critic approval: route to Writer.
-   After a `weak_analysis` verdict: return to Analyzer.
-   After a `missing_evidence` verdict: return to Research.
-   After two revisions: do not continue looping. If supported claims
    remain, route to Writer with `needs_manual_review`; otherwise stop
    with `insufficient_evidence`.

The graph has a recursion limit as an additional execution safeguard.

## 6. Failure handling

Agent nodes run through a guarded execution function. If a node raises
an exception, the wrapper records the agent name and error, updates the
workflow status to `failed`, adds a failure trace entry, and stops the
graph.

The Research and Analyzer agents also handle some per-query or
per-sub-question failures locally so one failed operation does not
automatically prevent all other independent operations from being
attempted.

## 7. External services and configuration

  -----------------------------------------------------------------------
  Service / dependency                Purpose
  ----------------------------------- -----------------------------------
  Groq API                            LLM calls for planning, relevance
                                      scoring, claim generation,
                                      critique, and report generation
                                      where configured.

  Day 17 RAG API                      Internal document retrieval through
                                      the configured `RAG_URL`.

  Tavily                              Web search when the selected source
                                      scope permits web research.

  ChromaDB / embedding pipeline       Used by the separate RAG
                                      application to index and retrieve
                                      document chunks.
  -----------------------------------------------------------------------

Configuration is loaded from environment files. API keys should remain
in local `.env` files and must not be committed to GitHub. Commit a
`.env.example` containing variable names and placeholder values instead.

Typical configuration variables include `GROQ_API_KEY`, `GROQ_MODEL`,
`TAVILY_API_KEY`, and `RAG_URL`. The RAG API is a separate process and
must have its own valid configuration.

## 8. Testing and verification record

The following results were observed during the project work:

  -----------------------------------------------------------------------
  Area                                Observed result
  ----------------------------------- -----------------------------------
  Graph routing and failure scenarios 12/12 route tests passed.

  Research Agent offline checks       9/9 passed.

  Analyzer offline checks             8/8 passed after the
                                      prompt-instruction update.

  Critic offline checks               7/7 passed after retry handling was
                                      added.

  Critic labelled live test           6/6 claim decisions matched the
                                      expected outcomes.

  Writer checks                       4/4 passed. These were validation
                                      checks; they do not by themselves
                                      establish a live Writer model call.

  Full integration run                Completed with no recorded agent
                                      errors and ended with
                                      `needs_manual_review` after two
                                      revisions.
  -----------------------------------------------------------------------

The full integration run is an important demonstration of end-to-end
execution. It did **not** produce an approved report: the Critic
continued to reject a vacation claim because its supporting quote could
not be verified, and the Coordinator correctly invoked the manual-review
fallback.

## 9. Known limitations and future improvements

The current implementation is a working prototype, not a
production-ready service.

### Known limitations observed during integration

1.  The vacation claim remained unverifiable after two revisions and was
    excluded from the final report.
2.  The Critic reported that the supporting quote was not present in the
    cited evidence. The exact point where the relevant passage became
    incomplete was not conclusively established.
3.  The final report had no checked findings for retirement benefits,
    professional development, or other benefits. This does not prove
    those benefits are absent from the handbook.
4.  Groq token-per-minute limits caused rate-limit responses during
    integration. Retry handling was added to the Critic, and the later
    full run progressed after retries.

### Future improvements

-   Inspect passage lengths at the RAG API, Research, Analyzer, and
    Critic boundaries to locate any truncation precisely.
-   Consider retrieving adjacent chunks when a relevant passage ends
    mid-sentence.
-   Improve revision prompts and claim decomposition so each claim
    expresses one independently verifiable fact.
-   Add integration tests for incomplete evidence, repeated claim
    rejection, and rate-limit recovery.
-   Evaluate report quality across multiple documents and research
    questions.
-   Add production controls for concurrency, observability, persistence,
    and service availability before deploying beyond a prototype.

## 10. Repository and security notes

Keep the project source files, tests, configuration example, and these
documentation files together in the GitHub repository. At minimum,
verify that the repository contains the actual working versions of:

-   `coordinator_agent.py`
-   `research_agent.py`
-   `analyzer_agent.py`
-   `critic_agent.py`
-   `writer_agent.py`
-   `research_graph.py`
-   `run_research.py`
-   `research_tests.py` and any other test modules used by the project

Also include any required dependency file (for example,
`requirements.txt`) and a `.env.example` with placeholders. Do not
commit `.env`, API keys, tokens, or generated secrets. Include run
outputs only if they are intended project artifacts and contain no
credentials or sensitive data.

## 11. How to run

Run commands from the Day-22 project directory with the project's
virtual environment activated.

``` bash
# Run the graph's routing and failure-handling checks
python research_graph.py

# Run individual offline checks
python research_agent.py
python analyzer_agent.py
python critic_agent.py
python writer_agent.py

# Run the full research workflow (requires configured services)
python run_research.py
```

The full workflow requires the Day 17 RAG API to be running for internal
research and valid credentials for the services used by the selected
source scope.
