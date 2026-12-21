# Baseline vs hybrid + reranking

| Measure | Baseline | Improved |
|---|---|---|
| Evidence in top 3 | 10/10 | 10/10 |
| Evidence ranked first | 8/10 | 9/10 |
| Mean reciprocal rank | 0.90 | 0.93 |
| Unanswerable correctly refused | 4/5 | 5/5 |
| Answerable wrongly refused | 0/10 | 0/10 |
| Average response time (s) | 0.72 | 1.08 |
| Errors | 0 | 0 |


## Observations
- Reranking moved Q5 from 2nd to 1st, but Q6 dropped from 2nd to 3rd.
- Top-3 retrieval was already 10/10 in the baseline, so there was little room to improve.
- U5: in 5 repeat runs, the baseline answered "90 calendar days" every time and the improved system answered "I don't know" every time. The introductory-period chunk was not in either system's top 3, so the improvement came from a different set of chunks, not from finding the relevant one.
- All 10 answerable answers in both runs were supported by retrieved text.
- Average response time rose by 0.36 s, mostly from reranking (about 0.28 s).
- Limitation: one document, 15 questions, one run each.