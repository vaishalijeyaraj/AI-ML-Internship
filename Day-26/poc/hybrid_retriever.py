"""Merges vector and BM25 results with Reciprocal Rank Fusion (RRF).

Cosine distances and BM25 scores are on different scales, so only the RANKS are
combined: each list gives a chunk 1 / (60 + rank), and the two are added.
"""
import rag_core

RRF_K = 60
POOL = 10    # candidates taken from each retriever


def fuse(*ranked_lists):
    scores = {}
    for chunks in ranked_lists:
        for rank, chunk in enumerate(chunks, start=1):
            scores[chunk] = scores.get(chunk, 0) + 1 / (RRF_K + rank)
    return sorted(scores, key=scores.get, reverse=True)


def search(col, bm25, question):
    """Returns (vector results, BM25 results, fused results), best first."""
    vector, _, _ = rag_core.retrieve(col, question, k=POOL)
    keyword = bm25.search(question, k=POOL)
    return vector, keyword, fuse(vector, keyword)
