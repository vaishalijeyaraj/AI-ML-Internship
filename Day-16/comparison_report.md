# Comparison report: effect of chunk size on a basic RAG system

## Setup
- Document: Public Counsel sample employee handbook (cleaned, about 90,000 characters)
- Embeddings: all-MiniLM-L6-v2. Vector store: ChromaDB (cosine). Retrieval: top 3
- LLM: openai/gpt-oss-20b on Groq, temperature 0, reasoning effort medium
- Chunk sizes: 200, 500, 1000 characters with 10% overlap
- Tests: 10 answerable and 2 unanswerable questions

## Retrieval results (10 answerable questions)
| Metric | 200 | 500 | 1000 |
|---|---|---|---|
| Chunks | 501 | 200 | 100 |
| Hit@3, strict | 0.30 | 0.80 | 0.90 |
| MRR, strict | 0.23 | 0.68 | 0.80 |
| Precision@3, strict | 0.10 | 0.27 | 0.30 |
| Hit@3, key phrase | 0.90 | 1.00 | 1.00 |
| MRR, key phrase | 0.77 | 0.82 | 0.90 |
| Precision@3, key phrase | 0.30 | 0.37 | 0.37 |
| Average context (characters) | 614 | 1514 | 3014 |

Strict: a chunk holds the full evidence sentence. Key phrase: a chunk holds the answer phrase.

## Response quality (manual scores, 1 to 5, average of 12 questions)
| Score | 200 | 500 | 1000 |
|---|---|---|---|
| Correctness | 4.50 | 4.92 | 4.92 |
| Faithfulness | 4.92 | 4.92 | 5.00 |
| Completeness | 4.42 | 4.83 | 4.83 |

The full response evaluation table is in `evaluation_table.csv`.

## Best chunk size
**1000 characters performed best** on these tests: highest or joint highest on every quality measure.
**500 characters is the better trade-off** if cost matters: nearly the same quality with about half the context.

## Findings
1. **Small chunks split information.** At 200 characters, 7 of 10 evidence sentences were not whole in any chunk. At 500 it was 2, and at 1000 it was 1.
2. **200 characters failed on the long rule (Q6, double-time pay).** The retrieved chunks did not contain the answer, and the model said "I don't know" instead of inventing one.
3. **500 characters answered Q6 with incomplete evidence.** The retrieved text was cut off before the "seventh consecutive day" part of the double-pay rule. The answer was right, but faithfulness was scored 4.
4. **All sizes omitted a condition in Q4 (voting leave):** time off applies only if the work schedule prevents voting.
5. **Unanswerable questions:** all sizes replied "I don't know" to both.
6. **FAISS and ChromaDB** returned the same top 3, in the same order, for all 10 questions at 500 characters.
7. **Retrieval and generation fail separately.** In the first run (reasoning effort low), the model sometimes said "I don't know" although the answer had been retrieved. Correct answers out of 10 were 8, 6 and 7 (200, 500, 1000). With medium effort they were 9, 10 and 10. In one diagnostic (Q3), the reasoning text held the right answer while the final reply did not. The exact cause is unknown.

## Limitations
- One document and only 10 answerable questions, so one question changes a score by 0.10. The gap between 500 and 1000 is small.
- Scores were given by hand by one person.
- Reasoning effort was chosen after testing some of the evaluation questions, which may flatter the results.
- 1000-character chunks give the LLM more text, so chunk size and context length change together.
- The document was cleaned before the notebook. At least one footnote marker ("xx") remains, and some source ambiguities are unchanged.
- The handbook is a sample template, not current legal guidance.