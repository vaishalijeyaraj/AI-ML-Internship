# Project Architecture

## 1. Purpose and scope
The engine checks factual claims in an LLM-generated answer against independently retrieved evidence. It must not rely only on the answer-generating model's opinion of its own response.

**In scope:** answer generation, claim extraction, evidence retrieval, claim verification, bounded correction, re-verification, and structured reporting.

**Out of scope for this plan:** user accounts, a production dashboard, paid data sources, large-scale distributed infrastructure, and guarantees that every claim can be verified.

## 2. High-level architecture

```text
User question
    |
    v
Answer generation
    |
    v
Claim extraction and decomposition
    |
    v
Independent evidence retrieval
  |-- Web search
  |-- BM25 retrieval
  `-- Semantic retrieval
    |
    v
Evidence ranking and filtering
    |
    v
Claim verification
  |-- Supported
  |-- Contradicted
  `-- Insufficient evidence
    |
    v
Correction of contradicted claims (bounded)
    |
    v
Re-verification
    |
    v
Structured report with evidence and uncertainty
```

## 3. Component responsibilities and interfaces

| Component | Input | Output | Responsibility |
|---|---|---|---|
| Answer generator | User question | Draft answer | Generate the response to inspect |
| Claim extractor | Draft answer | Claim list | Identify factual statements |
| Claim decomposer | Claim list | Atomic claims | Split compound claims where needed |
| Evidence retriever | Atomic claim | Candidate evidence | Search independent sources |
| Evidence ranker | Candidate evidence | Ranked evidence | Filter duplicates and rank relevance |
| Verification engine | Claim + ranked evidence | Label + rationale | Classify support, contradiction, or insufficient evidence |
| Correction engine | Contradicted claim + evidence | Proposed correction | Produce evidence-grounded replacement |
| Re-verifier | Corrected claim + evidence | New verification result | Check the correction; stop after bounded attempts |
| Report builder | Claims + results + sources | Structured report | Present status, evidence, and limitations |
| API/orchestrator | Request | Workflow result | Validate input and coordinate components |

## 4. Key design decisions
- Verify at claim level rather than assigning one label to an entire answer.
- Keep generation and verification as separate workflow stages.
- Preserve source URL, title, and relevant evidence text for traceability.
- Use **insufficient evidence** when evidence is missing or inconclusive; do not automatically call it a hallucination.
- Treat confidence as an uncertainty signal, not proof of truth.
- Limit correction attempts (initial proposal: one correction attempt) to prevent loops.
- Surface conflicting or low-quality evidence instead of forcing a confident verdict.

## 5. Proposed technology
| Area | Proposed option | Reason |
|---|---|---|
| LLM access | Groq API | Low-cost/free-tier experimentation, subject to limits |
| Web evidence | Tavily | Search interface for external evidence |
| Retrieval | BM25 + semantic similarity | Combine lexical and semantic matching |
| Verification | NLI model or evidence-grounded LLM assessment | Assess claim/evidence relationship |
| Orchestration | LangGraph | Explicit, controllable workflow and retry path |
| API/schema | FastAPI + Pydantic | Typed request and response contracts |
| Testing | Pytest | Unit and integration tests |

The team should validate provider quotas, model availability, latency, and licensing before implementation.

## 6. Important quality considerations
- Search results are not automatically authoritative evidence.
- Source freshness, credibility, and agreement may affect verification.
- The system should retain evidence and explain why a claim received its label.
- Evaluation must include supported, contradicted, and unanswerable claims.
