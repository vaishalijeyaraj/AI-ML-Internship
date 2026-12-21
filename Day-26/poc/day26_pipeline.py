"""
Day 26 improved pipeline: vector + BM25 -> RRF -> reranker -> Day-17 generation.

    python day26_pipeline.py --check   # rank of the right chunk at each stage (no Groq calls)
"""
import time

import baseline
import hybrid_retriever
import rag_core
import reranker
from bm25_retriever import BM25Retriever


def retrieve(col, bm25, question):
    """Returns the chunks at every stage and the time each step took."""
    start = time.perf_counter()
    vector, keyword, fused = hybrid_retriever.search(col, bm25, question)
    searched = time.perf_counter()
    final = reranker.rerank(question, fused, top_k=rag_core.TOP_K)
    done = time.perf_counter()
    stages = {"vector": vector, "bm25": keyword, "hybrid": fused, "reranked": final}
    return stages, {"search_s": searched - start, "rerank_s": done - searched}


def ask(col, bm25, question):
    stages, timings = retrieve(col, bm25, question)
    start = time.perf_counter()
    answer = rag_core.ask_llm(question, stages["reranked"])   # same generation as baseline
    timings["llm_s"] = time.perf_counter() - start
    return answer, stages["reranked"], timings


def check():
    questions = baseline.load_questions()
    col, _ = baseline.build_index()
    bm25 = BM25Retriever(col)
    print("Rank of the right chunk (- = not in that list)")
    print(f"{'id':5}{'vector':>8}{'bm25':>8}{'hybrid':>8}{'reranked':>10}")
    for q in questions:
        needle = q["evidence_sentence"]
        if q["id"] == "U5":                 # not answerable, but we track this chunk
            needle = "introductory period"
        if not needle:
            continue
        stages, _ = retrieve(col, bm25, q["question"])
        r = {name: baseline.rank_of(needle, chunks) or "-" for name, chunks in stages.items()}
        print(f"{q['id']:5}{r['vector']:>8}{r['bm25']:>8}{r['hybrid']:>8}{r['reranked']:>10}")


if __name__ == "__main__":
    check()
