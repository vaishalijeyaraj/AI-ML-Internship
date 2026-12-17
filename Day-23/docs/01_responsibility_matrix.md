# Day 22 --- Multi-Agent System Responsibility Matrix

**Project:** LangGraph Multi-Agent Research Assistant\
**Purpose:** Define the responsibility, inputs, outputs, and boundaries
of each agent.

## 1. Agent responsibility matrix

  -----------------------------------------------------------------------------------
  Agent /         Main             Inputs           Outputs          Responsibility
  component       responsibility                                     boundary
  --------------- ---------------- ---------------- ---------------- ----------------
  **Coordinator   Understand the   Original         Sub-questions;   Plans and
  Agent**         user's research  question;        source scope     coordinates. It
                  question, create available        (`internal`,     does not
                  focused          document         `web`, or        independently
                  sub-questions,   information.     `both`).         establish
                  and select the                                     factual answers.
                  permitted source                                   
                  scope.                                             

  **Research      Retrieve         Sub-questions;   Evidence         Collects and
  Agent**         relevant         source scope;    findings with    ranks evidence.
                  evidence for     prior findings   evidence IDs,    It does not
                  each             and Critic       source type,     approve claims
                  sub-question     feedback during  source           or write the
                  from the source  a revision.      reference, and   final report.
                  types permitted                   text; retrieval  
                  by the selected                   errors where     
                  scope.                            applicable.      

  **Analyzer      Convert          Sub-questions;   Claims with      Extracts claims
  Agent**         retrieved        findings         claim IDs and    from evidence.
                  evidence into    associated with  the evidence IDs It must not
                  concise,         each             supporting each  invent facts or
                  independently    sub-question;    claim.           add conditions
                  checkable        prior claims and                  absent from the
                  factual claims.  Critic feedback                   evidence.
                                   during revision.                  

  **Critic        Evaluate each    Claims; cited    Claim support    Reviews claims.
  Agent**         claim against    findings;        decisions,       It does not
                  the evidence IDs sub-questions;   review scores,   create new
                  cited by that    source scope.    unsupported      evidence or
                  claim and assess                  claim IDs,       silently rewrite
                  the overall                       verdict, and     claims. Python
                  analysis.                         feedback.        validation
                                                                     checks that
                                                                     returned
                                                                     supporting
                                                                     quotes occur in
                                                                     the cited
                                                                     evidence.

  **Writer        Produce a        Question;        Final report     Writes from
  Agent**         traceable        sub-questions;   with summary,    checked claims.
                  Markdown         findings;        detailed         Rejected claims
                  research report  claims; Critic   findings,        are excluded;
                  using claims     results;         limitations, and evidence gaps
                  that passed the  workflow status. source           and
                  Critic's checks.                  references.      manual-review
                                                                     status are
                                                                     disclosed.

  **LangGraph     Orchestrate      Shared research  Next node,       Controls
  Coordinator /   agent execution, state and each   status, revision workflow
  graph**         route between    agent's result.  count, trace,    progression. It
                  stages, enforce                   errors, and      does not replace
                  the revision                      final report.    the specialist
                  limit, and                                         agents' work.
                  handle agent                                       
                  failures.                                          
  -----------------------------------------------------------------------------------

## 2. Shared responsibility rules

1.  **Evidence-first:** factual claims must be grounded in retrieved
    findings.
2.  **Traceability:** every claim carries one or more evidence IDs;
    report citations map back to source references.
3.  **Separation of duties:** Research retrieves evidence, Analyzer
    formulates claims, Critic checks them, and Writer reports only
    checked claims.
4.  **Bounded revisions:** the workflow allows a maximum of two revision
    cycles.
5.  **Safe fallback:** if the revision limit is reached, the Coordinator
    routes to manual review when supported claims remain; if no
    supported claims remain, the workflow ends with insufficient
    evidence.
6.  **Failure visibility:** agent exceptions are caught by the graph's
    guarded execution path and recorded in the shared state.
7.  **No unsupported completion:** missing evidence is reported as a
    gap; it is not treated as proof that the information does not exist.

## 3. Critic review dimensions

  -----------------------------------------------------------------------
  Dimension                           What it checks
  ----------------------------------- -----------------------------------
  **Coverage**                        Whether sub-questions for which
                                      evidence exists are addressed.

  **Depth**                           Whether claims preserve the
                                      relevant details, numbers,
                                      conditions, and qualifications.

  **Coherence**                       Whether the claims form a
                                      consistent answer without
                                      unsupported contradictions or
                                      distortions.
  -----------------------------------------------------------------------

The approval threshold used by the graph is **7/10** for each review
dimension. The Critic can also reject individual claims even when the
overall scores are high.

## 4. Workflow statuses

  -----------------------------------------------------------------------
  Status                              Meaning
  ----------------------------------- -----------------------------------
  `running`                           The workflow is still executing.

  `approved`                          The Critic's approval conditions
                                      were met and the Writer completed
                                      the report.

  `needs_manual_review`               The revision limit was reached, but
                                      at least some supported claims
                                      remained and were used for a
                                      qualified report.

  `insufficient_evidence`             The workflow could not produce
                                      supported claims suitable for a
                                      report.

  `failed`                            An agent or workflow stage failed;
                                      the error is recorded.
  -----------------------------------------------------------------------

## 5. Implementation files

The responsibility boundaries are implemented across these project
files:

-   `coordinator_agent.py`
-   `research_agent.py`
-   `analyzer_agent.py`
-   `critic_agent.py`
-   `writer_agent.py`
-   `research_graph.py`
-   `run_research.py`

Keep the actual source files in the GitHub repository alongside this
matrix. This document describes their responsibilities; it is not a
replacement for the implementation.
