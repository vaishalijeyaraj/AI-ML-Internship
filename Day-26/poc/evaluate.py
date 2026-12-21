"""
Day 26, step 3: run the improved pipeline on the same 15 questions and compare.
Run baseline.py first. Then:  python evaluate.py
"""
import csv
import time

import baseline
import day26_pipeline
import rag_core
import reranker
from bm25_retriever import BM25Retriever

RESULTS = baseline.HERE / "results"


def run():
    questions = baseline.load_questions()
    col, _ = baseline.build_index()
    bm25 = BM25Retriever(col)
    rag_core.embed(["warm up"])                    # load both models before timing
    reranker.rerank("warm up", ["warm up"])
    rows = []
    for n, q in enumerate(questions):
        error, answer, docs, t = "", "", [], {}
        try:
            answer, docs, t = day26_pipeline.ask(col, bm25, q["question"])
        except rag_core.LLMError as e:
            error = e.message
        rows.append({
            "id": q["id"], "answerable": q["answerable"], "question": q["question"],
            "expected_answer": q["expected_answer"], "answer": answer,
            "refused": "" if error else baseline.is_refusal(answer),
            "evidence_rank": baseline.rank_of(q["evidence_sentence"], docs) or "",
            "supported_manual": "",
            "search_s": round(t.get("search_s", 0), 3),
            "rerank_s": round(t.get("rerank_s", 0), 3),
            "llm_s": round(t.get("llm_s", 0), 3),
            "error": error, "chunks": "\n---\n".join(docs),
        })
        print(q["id"], "|", error or answer)
        if n < len(questions) - 1:
            time.sleep(baseline.SLEEP_SECONDS)
    with (RESULTS / "improved_results.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows


def summarise(rows, time_columns):
    rows = [{k: str(v) for k, v in r.items()} for r in rows]
    ok = [r for r in rows if not r["error"]]
    yes = [r for r in rows if r["answerable"].lower() == "true"]
    no = [r for r in rows if r["answerable"].lower() != "true"]
    refused = lambda r: r["refused"].lower() == "true"
    ranks = [int(r["evidence_rank"]) for r in yes if r["evidence_rank"]]
    seconds = sum(float(r[c]) for r in ok for c in time_columns) / max(len(ok), 1)
    return {
        "Evidence in top 3": f"{len(ranks)}/{len(yes)}",
        "Evidence ranked first": f"{ranks.count(1)}/{len(yes)}",
        "Mean reciprocal rank": f"{sum(1 / r for r in ranks) / len(yes):.2f}",
        "Unanswerable correctly refused": f"{sum(map(refused, no))}/{len(no)}",
        "Answerable wrongly refused": f"{sum(map(refused, yes))}/{len(yes)}",
        "Average response time (s)": f"{seconds:.2f}",
        "Errors": str(len(rows) - len(ok)),
    }


def main():
    baseline.load_dotenv(baseline.REPO / "Day-17" / ".env")
    with baseline.RESULTS.open(encoding="utf-8-sig", errors="replace", newline="") as f:
        before = summarise(list(csv.DictReader(f)), ["retrieval_s", "llm_s"])
    after = summarise(run(), ["search_s", "rerank_s", "llm_s"])
    lines = ["# Baseline vs hybrid + reranking", "",
             "| Measure | Baseline | Improved |", "|---|---|---|"]
    lines += [f"| {k} | {before[k]} | {after[k]} |" for k in before]
    report = "\n".join(lines) + "\n"
    (RESULTS / "evaluation_report.md").write_text(report, encoding="utf-8")
    print("\n" + report)


if __name__ == "__main__":
    main()
