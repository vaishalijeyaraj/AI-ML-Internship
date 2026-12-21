# Day 26: AI Specialization & Ethics

**Specialization:** Advanced RAG. **Ethics case study:** Moffatt v. Air Canada.

## What I implemented
I built a Day-26 retrieval pipeline using BM25 keyword search, Reciprocal Rank Fusion and a cross-encoder reranker, while reusing Day-17's chunking, embeddings and answer generation. Day-17 remains unchanged.

```
question -> vector search + BM25 -> RRF -> reranker -> top 3 -> LLM
```

## Results
Evaluated on 15 questions (10 answerable, 5 unanswerable) from a sample employee handbook.

| Measure | Baseline | Hybrid + reranking |
|---|---|---|
| Evidence in top 3 (of 10) | 10 | 10 |
| Evidence ranked first (of 10) | 8 | 9 |
| Mean reciprocal rank | 0.90 | 0.93 |
| Unanswerable refused (of 5) | 4 | 5 |
| Answerable wrongly refused (of 10) | 0 | 0 |
| Average response time | 0.72 s | 1.08 s |

The improved pipeline increased first-ranked evidence from 8/10 to 9/10 and MRR from 0.90 to 0.93. Top-three evidence retrieval remained unchanged at 10/10, while average response time increased from 0.72 to 1.08 seconds.

## Limitations
- One document, 15 questions, so the results may not generalise.
- One question (Q6) ranked worse after reranking.
- The extra correct refusal (U5) happened without retrieving the relevant passage.
- Bias was not tested.
- Questions and retrieved passages are sent to Groq.

## How to run
Needs the `Day-16` and `Day-17` folders, and `GROQ_API_KEY` in `Day-17/.env`.

```
cd Day-26/poc
pip install -r requirements.txt
python baseline.py
python evaluate.py
```

The first run downloads the models. Running these again overwrites the files in `results/`, including manual notes.

## Deliverables
- [Advanced RAG notes](specialization/advanced-rag-notes.md)
- [Proof of concept](poc/) and [evaluation report](poc/results/evaluation_report.md)
- [Case study](case-study/moffatt-v-air-canada.md) and [references](case-study/references.md)
- [Prevention recommendations](responsible-ai/prevention-recommendations.md)
- [Responsible AI summary](responsible-ai/responsible-ai-summary.md)
- [Proposed company guidelines](responsible-ai/company-guidelines.md)