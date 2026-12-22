# Project Timeline

**Planned duration:** 6 weeks · **Sprint length:** 2 weeks  
Dates are intentionally expressed as relative weeks until the team confirms a start date.

## 1. Schedule

| Period | Tasks | Main work | Milestone / evidence of progress |
|---|---|---|---|
| Week 1 | T01–T04 | Requirements, approach research, repository and working agreements | Scope agreed; repository ready |
| Week 2 | T05–T08 | LLM integration, claim extraction, decomposition and schema validation | **M1:** Claim-processing pipeline demonstrated |
| Week 3 | T09–T11 | Web search, BM25 and semantic retrieval | Evidence candidates retrieved for sample claims |
| Week 4 | T12–T16 | Evidence ranking, verification design, classification and uncertainty | **M2:** Claim-level verification demonstrated |
| Week 5 | T17–T21 | Correction, re-verification, retry handling, API and orchestration | Integrated workflow runs end to end |
| Week 6 | T22–T24 | Structured reports, testing, evaluation and documentation | **M3:** Evaluated project increment and final report |

## 2. Milestone checks

- **M1 – Claim processing:** Given a question, the system generates an answer and returns validated factual claims.
- **M2 – Verification:** Given a claim, the system retrieves evidence and returns a supported, contradicted, or insufficient-evidence result.
- **M3 – Integrated increment:** The API returns a structured report, correction is bounded and re-verified, and evaluation results and limitations are documented.

## 3. Critical dependencies
- T05 must precede T06; T06 supports T07 and T08.
- T09 supports T10 and T11; T10 and T11 feed T12.
- T08 and T12 are prerequisites for T13 and T14.
- T14 supports T16; T16 feeds T17, followed by T18 and T19.
- T20 and the core modules are integrated in T21; T21 and T22 feed T23; T23 feeds T24.

Some work can proceed in parallel. For example, API scaffolding (T20) can begin while correction logic is being developed, provided the request and response contracts are agreed.

## 4. Tracking and change control
Review progress during daily stand-ups and at each sprint review. If a task slips, first assess its impact on dependent tasks and the sprint goal. Re-scope or move lower-priority work with the team rather than silently extending the timeline.

**Planning assumption:** The six-week schedule is an estimate, not a committed delivery date. Confirm team capacity, availability, and technical feasibility before treating it as a baseline.
