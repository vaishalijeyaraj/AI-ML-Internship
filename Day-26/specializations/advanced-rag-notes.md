# Advanced RAG Notes (Day 26)

## 1. Traditional vs Advanced RAG
**Traditional RAG:** chunk documents, embed them, retrieve the closest chunks to the question, and give them to the LLM. My Day-17 system does this.

**Advanced RAG:** adds steps before, during or after retrieval so the LLM gets better context.

```
Traditional:  question -> vector search -> top 3 -> LLM
My PoC:       question -> vector search + BM25 -> RRF -> reranker -> top 3 -> LLM
```

## 2. Hybrid search (implemented)
- **Vector search** compares meaning. It can match different wording but may miss a rare exact term.
- **BM25** scores exact word matches. Rare words count more, and long chunks are adjusted for length. It does not understand synonyms.
- **Reciprocal Rank Fusion (RRF)** merges the two lists by rank, because cosine distance and BM25 scores are on different scales:

```
RRF(d) = sum over each list L that contains chunk d of  1 / (60 + rank_L(d))
```

`rank_L(d)` is the position of `d` in list `L`, starting at 1. Here the lists are the vector results and the BM25 results.

A side effect of RRF: a chunk found by both methods usually beats a chunk found by only one. A chunk ranked 2nd by BM25 alone scores 1/62 = 0.016, while a chunk ranked 10th in both scores 2/70 = 0.029.

## 3. Reranking (implemented)
A **bi-encoder** (my embedding model) turns the question and the chunk into independent embeddings, which are then compared. A **cross-encoder** processes the question and chunk **jointly**, so it can judge their relevance more directly. This is usually more accurate but slower, so it only scores the few candidates from hybrid search. I used `cross-encoder/ms-marco-MiniLM-L-6-v2` and kept the top 3.

## 4. Query transformation (theory only)
Changing the question before searching:
- **Rewriting:** turn a vague question into a clear one.
- **Multi-query:** search several phrasings and merge the results.
- **Decomposition:** split a complex question into smaller ones.
- **HyDE:** generate a hypothetical answer and search with its embedding.

Risk: each usually adds an LLM call, and a bad rewrite can change the meaning.

## 5. Context optimization (theory only)
Sending less irrelevant text to the LLM:
- Remove duplicate or overlapping chunks.
- Keep only the relevant sentences (compression).
- Chunk by section or sentence instead of fixed characters.
- Retrieve small chunks but pass their larger parent section to the LLM.

In my project, the Q1 evidence sentence crossed a fixed 1000-character chunk boundary, so no chunk held all of it. I shortened the evaluation evidence sentence (for both systems) to the part inside one chunk. This is a practical limitation of character-based chunking.

## 6. Retrieval evaluation
- **Top-3 hit:** is the evidence in the first three chunks?
- **Mean reciprocal rank (MRR):** average of 1/rank of the evidence, so 1st = 1, 2nd = 0.5, and not found = 0. I calculate it over the 10 answerable questions only.
- **Refusal:** are unanswerable questions refused, without refusing answerable ones?
- **Response time:** what does the improvement cost?

## 7. My results (15 questions, one handbook)
| Measure | Baseline | Hybrid + reranking |
|---|---|---|
| Evidence in top 3 (of 10) | 10 | 10 |
| Evidence ranked first (of 10) | 8 | 9 |
| MRR | 0.90 | 0.93 |
| Unanswerable refused (of 5) | 4 | 5 |
| Answerable wrongly refused (of 10) | 0 | 0 |
| Average response time | 0.72 s | 1.08 s |

**What I learned**
- Hybrid search alone ranked the evidence first less often than vector search (7 vs 8). The gain appeared after reranking.
- Not every question improved: Q5 went from 2nd to 1st, Q6 from 2nd to 3rd.
- The baseline invented "90 calendar days" for U5 in all 5 repeat runs; the improved system refused all 5. The relevant chunk was still not retrieved, so this is not a retrieval fix, and five runs on one question do not establish general reliability.
- The test set is small, so these results do not show the method is better in general.