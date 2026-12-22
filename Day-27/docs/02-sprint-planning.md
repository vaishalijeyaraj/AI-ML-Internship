# Sprint Planning Document

## 1. Project and delivery approach
**Project:** AI Hallucination Detection & Self-Verification Engine  
**Duration:** 6 weeks · **Sprint length:** 2 weeks · **Sprints:** 3

Use a Scrum-inspired workflow. The product backlog is the complete prioritized task list in `03-task-priority-table.xlsx`. At sprint planning, confirm capacity, assign owners, and select the sprint tasks. The sprint plan below is the proposed baseline and can be adjusted after technical discovery.

### Working agreements
- Keep work small enough to review and test.
- Raise blockers during the daily stand-up rather than waiting for the sprint review.
- Integrate through pull requests and code review.
- Demonstrate working behaviour at the sprint review.
- Record one or two practical improvements at the retrospective.

## 2. Sprint 1 – Foundation and claim processing (Weeks 1–2)

**Sprint goal:** Establish the project scope and produce structured, atomic factual claims from a generated answer.

| Task | What the team does | Expected output / completion check |
|---|---|---|
| T01 – Define requirements | Agree the problem, intended user, input, expected output, core use cases, and project boundaries. | A reviewed scope and requirements note. |
| T02 – Identify system requirements | Define functional requirements and quality needs such as traceability, response structure, failure handling, and resource limits. | Prioritized functional and non-functional requirements. |
| T03 – Research detection approaches | Compare claim extraction, retrieval-based verification, NLI, evidence ranking, and correction approaches. Record trade-offs and feasible free-tier options. | Short approach comparison and selected baseline. |
| T04 – Set up repository | Create the repository, initial folder structure, README, environment example, ignore rules, and branch/PR conventions. | Team can clone the repo and follow the agreed workflow. |
| T05 – Integrate answer generation | Define request/response schema, connect the selected LLM provider, handle missing credentials and provider errors. | A question returns a draft answer through a small tested module. |
| T06 – Implement claim extraction | Prompt or configure the model to identify factual statements and return structured claim objects. Handle malformed output. | Draft answer produces a validated list of claims. |
| T07 – Implement claim decomposition | Split compound claims into smaller independently checkable claims while preserving meaning. | Compound examples are decomposed into atomic claims. |
| T08 – Validate claim structure | Define Pydantic/schema rules for claim IDs, text, and metadata; reject or safely handle invalid outputs. | Valid claims pass schema checks; invalid outputs produce controlled errors. |

**Sprint 1 increment:** A working claim-processing pipeline: question → draft answer → structured claims.

**Sprint review demonstration:** Show at least a few sample questions, the generated answer, extracted claims, and a compound claim split into atomic claims.

**Sprint risks:** Provider limits, inconsistent structured output, and over-decomposition. Use small test examples, schema validation, and a fallback for malformed output.

## 3. Sprint 2 – Evidence retrieval and verification (Weeks 3–4)

**Sprint goal:** Retrieve independent evidence for each claim and assign an evidence-grounded verification label.

| Task | What the team does | Expected output / completion check |
|---|---|---|
| T09 – Integrate web search | Connect the search provider, define query construction, capture title/URL/snippet, and handle empty results or API errors. | A claim can retrieve traceable candidate sources. |
| T10 – Implement BM25 retrieval | Tokenize claims and evidence, build a lexical retrieval baseline, and return ranked passages. | Relevant keyword-based passages are ranked for test queries. |
| T11 – Implement semantic retrieval | Embed claims and candidate passages, compare similarity, and return semantically related evidence. | Semantically relevant passages can be retrieved, including paraphrases. |
| T12 – Rank and filter evidence | Combine or compare retrieval results, remove duplicates, apply relevance thresholds, and retain source metadata. | A compact ranked evidence set is returned per claim. |
| T13 – Design verification mechanism | Define the evidence-to-claim assessment prompt or NLI interface, label definitions, and output schema. | Verification contract and representative test cases are documented. |
| T14 – Implement claim classification | Assess each claim against retrieved evidence and return supported, contradicted, or insufficient evidence with a rationale. | Each test claim receives a valid label and evidence-linked explanation. |
| T15 – Implement confidence estimation | Define a transparent confidence signal based on evidence strength/consistency; avoid presenting it as calibrated probability unless evaluated. | Result includes a documented uncertainty score or band. |
| T16 – Identify unreliable claims | Aggregate claim-level results and flag contradicted or insufficiently supported claims without conflating the two. | Answer-level summary identifies claims needing attention. |

**Sprint 2 increment:** An evidence-backed verification pipeline that classifies claims individually.

**Sprint review demonstration:** Show one supported claim, one contradicted claim, and one claim for which evidence is insufficient. Display the sources used.

**Sprint risks:** Weak or conflicting search results, source quality, and model inconsistency. Preserve source metadata and allow an inconclusive result.

## 4. Sprint 3 – Correction, integration, and evaluation (Weeks 5–6)

**Sprint goal:** Complete a bounded correction workflow, expose it through an API, and evaluate the integrated system.

| Task | What the team does | Expected output / completion check |
|---|---|---|
| T17 – Implement evidence-based correction | For contradicted claims, generate a replacement using the retrieved evidence; retain the original claim and source trail. | A proposed correction is produced with supporting evidence references. |
| T18 – Implement re-verification | Send the corrected claim through verification again and record the new result. | Corrected claims receive a fresh verification result. |
| T19 – Handle correction failures | Set a retry limit, handle provider errors and unresolved contradictions, and preserve the original result. | Workflow stops safely and reports unresolved cases. |
| T20 – Develop FastAPI endpoints | Define request/response models, validation, error responses, and an endpoint to run verification. | API accepts a request and returns a structured result. |
| T21 – Integrate modules with LangGraph | Connect generation, claim processing, retrieval, verification, and conditional correction nodes. Define state and routing. | End-to-end graph executes expected and failure paths. |
| T22 – Build verification reports | Return claim text, label, rationale, evidence references, correction status, and overall summary. | Response is consistent, readable, and schema-validated. |
| T23 – Test the system | Add unit tests for components and integration tests for the main workflow, including errors and insufficient evidence. | Agreed test suite passes; failures are documented. |
| T24 – Evaluate and document | Prepare a small labelled evaluation set, measure claim-level outcomes, inspect errors, and document limitations. | Evaluation report includes method, metrics, results, and known limitations. |

**Sprint 3 increment:** An integrated API workflow with bounded correction, structured evidence reports, tests, and an initial evaluation.

**Sprint review demonstration:** Run an end-to-end example and show the original claim, evidence, verification label, correction (if applicable), and final report.

**Sprint risks:** Integration delays and correction introducing new errors. Integrate early, keep interfaces stable, and re-verify corrections.

## 5. Definition of done
A task is complete when its expected output is produced, acceptance checks pass, relevant tests are added or updated, errors are handled, and changes are reviewed and merged. Documentation is updated where the task changes an interface or workflow.

## 6. Sprint ceremonies
| Ceremony | When | Expected result |
|---|---|---|
| Sprint planning | Start of each sprint | Agreed goal, selected tasks, owners, and dependencies |
| Daily stand-up | Each working day | Progress, next step, blockers |
| Sprint review | End of each sprint | Demonstrated increment and feedback |
| Retrospective | After review | Small, actionable process improvements |
