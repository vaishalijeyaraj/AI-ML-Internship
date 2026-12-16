# Day 22 --- Multi-Agent Workflow Diagram

**Project:** LangGraph Multi-Agent Research Assistant

## 1. Main workflow

The Coordinator starts the workflow and sends the task through the
specialist agents. Every specialist returns control to the Coordinator,
which decides the next step.

``` mermaid
flowchart TD
    START([Start: Research question]) --> COORD[Coordinator Agent]
    COORD --> PLAN[Create sub-questions<br/>and choose source scope]
    PLAN --> RESEARCH[Research Agent]
    RESEARCH --> EVIDENCE[Retrieve and rank evidence]
    EVIDENCE --> COORD2[Coordinator]
    COORD2 --> ANALYZER[Analyzer Agent]
    ANALYZER --> CLAIMS[Generate evidence-linked claims]
    CLAIMS --> COORD3[Coordinator]
    COORD3 --> CRITIC[Critic Agent]
    CRITIC --> REVIEW[Verify claims and score analysis]
    REVIEW --> COORD4[Coordinator]

    COORD4 -->|Approved| WRITER[Writer Agent]
    COORD4 -->|Weak analysis| CHECK1{Revision limit reached?}
    COORD4 -->|Missing evidence| CHECK2{Revision limit reached?}

    CHECK1 -->|No| ANALYZER
    CHECK2 -->|No| RESEARCH
    CHECK1 -->|Yes| SUPPORTED{Any supported claims?}
    CHECK2 -->|Yes| SUPPORTED

    SUPPORTED -->|Yes| MANUAL[Writer: needs_manual_review]
    SUPPORTED -->|No| INSUFFICIENT[insufficient_evidence]

    WRITER --> REPORT[Generate Markdown report]
    MANUAL --> REPORT
    REPORT --> END([End])
    INSUFFICIENT --> END
```

## 2. Routing rules

  -----------------------------------------------------------------------
  Critic / workflow outcome           Coordinator action
  ----------------------------------- -----------------------------------
  `approved`                          Route to Writer and complete the
                                      report.

  `weak_analysis`                     Return to Analyzer so claims can be
                                      corrected using Critic feedback.

  `missing_evidence`                  Return to Research so additional
                                      evidence can be sought within the
                                      selected source scope.

  Revision limit reached, with        Route to Writer with
  supported claims remaining          `needs_manual_review`.

  Revision limit reached, with no     Stop with `insufficient_evidence`.
  supported claims remaining          

  No findings after research          Stop with `insufficient_evidence`.

  Agent exception                     Record the error, mark the workflow
                                      `failed`, and stop safely.
  -----------------------------------------------------------------------

## 3. Revision policy

-   Maximum revisions: **2**.
-   A weak-analysis verdict sends the workflow back to the Analyzer.
-   A missing-evidence verdict sends the workflow back to the Research
    Agent.
-   The Coordinator prevents an unlimited loop.
-   If the maximum is reached, the system does not claim that the
    analysis was approved. It either creates a qualified manual-review
    report from supported claims or stops for insufficient evidence.

## 4. Agent failure handling

Each agent node is executed through a guarded wrapper. When an agent
raises an exception, the graph records the failing agent and error in
the shared state, adds a failure entry to the trace, and ends the
workflow with `failed`.

## 5. Reading the diagram

-   **Rectangles** represent agents or processing stages.
-   **Diamonds** represent conditional decisions.
-   **Coordinator** is the control point for routing.
-   **Research → Analyzer → Critic → Writer** is the normal forward
    path, with conditional returns to Research or Analyzer when review
    identifies a problem.
