"""
Day 26, step 1: baseline evaluation of the unchanged Day-17 retrieval.

Place this file in  AI-ML-Internship/Day-26/poc/  and run it from there:
    python baseline.py --check    # builds questions + index, checks evidence (no Groq calls)
    python baseline.py            # full baseline run
Day-16 and Day-17 are only read, never changed.
"""
import csv
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "Day-17"))

from dotenv import load_dotenv

import rag_core

HANDBOOK = REPO / "Day-16" / "public_counsel_employee_handbook_RAG.txt"
DAY16_QUESTIONS = REPO / "Day-16" / "test_questions.json"
QUESTIONS = HERE / "evaluation_questions.json"
STORE = HERE / "chroma_store"
RESULTS = HERE / "results" / "baseline_results.csv"
SLEEP_SECONDS = 12   # same pause as Day 17, to avoid Groq rate limits

NEW_UNANSWERABLE = [
    ("U3", "What percentage of the health insurance premium does the company pay?"),
    ("U4", "Does the company match employee 401(k) contributions?"),
    ("U5", "How long is the introductory period for new employees?"),
]


def load_questions():
    """Day-16's 12 questions plus 3 new unanswerable ones. Written once, then reused."""
    if not QUESTIONS.exists():
        questions = json.loads(DAY16_QUESTIONS.read_text(encoding="utf-8-sig"))
        for qid, text in NEW_UNANSWERABLE:
            questions.append({
                "id": qid, "question": text, "expected_answer": "I don't know.",
                "evidence_sentence": None, "key_phrase": None, "answerable": False,
            })
        QUESTIONS.write_text(json.dumps(questions, indent=2, ensure_ascii=False), encoding="utf-8")
    return json.loads(QUESTIONS.read_text(encoding="utf-8"))


def build_index():
    """Same cleaning, chunking and IDs as a .txt upload in Day-17."""
    data = HANDBOOK.read_bytes()
    doc_id = hashlib.sha256(data).hexdigest()[:12]
    docs = rag_core.chunk_text(
        rag_core.clean_text(data.decode("utf-8-sig")),
        rag_core.CHUNK_SIZE, rag_core.OVERLAP_RATIO,
    )
    ids = [f"{doc_id}-{i}" for i in range(len(docs))]
    metas = [{"doc_id": doc_id, "filename": HANDBOOK.name, "file_type": "txt",
              "chunk_index": i, "chunk_total": len(docs)} for i in range(len(docs))]
    col = rag_core.open_collection(str(STORE))
    if col.count() == 0:
        rag_core.add_chunks(col, ids, docs, metas)
    elif set(col.get()["ids"]) != set(ids):
        sys.exit(f"The handbook has changed. Delete the folder {STORE} and run again.")
    return col, docs


def rank_of(needle, chunks):
    """1 = first chunk. None = not found."""
    if not needle:
        return None
    for position, chunk in enumerate(chunks, start=1):
        if needle.lower() in chunk.lower():
            return position
    return None


def is_refusal(answer):
    return "don't know" in answer.lower().replace("\u2019", "'")


def check_evidence(questions, chunks):
    bad = [q["id"] for q in questions
           if q["answerable"] and not rank_of(q["evidence_sentence"], chunks)]
    print(f"{len(chunks)} chunks in the index.")
    print("Evidence sentences not fully inside any chunk:", ", ".join(bad) or "none")


def main():
    load_dotenv(REPO / "Day-17" / ".env")
    questions = load_questions()
    col, chunks = build_index()
    check_evidence(questions, chunks)
    if "--check" in sys.argv:
        return

    rag_core.embed(["warm up"])   # model loading must not count as response time
    rows = []
    for n, q in enumerate(questions):
        start = time.perf_counter()
        docs, _, _ = rag_core.retrieve(col, q["question"])
        retrieved = time.perf_counter()
        try:
            answer, error = rag_core.ask_llm(q["question"], docs), ""
        except rag_core.LLMError as e:
            answer, error = "", e.message
        done = time.perf_counter()

        rows.append({
            "id": q["id"],
            "answerable": q["answerable"],
            "question": q["question"],
            "expected_answer": q["expected_answer"],
            "answer": answer,
            "refused": "" if error else is_refusal(answer),
            "evidence_rank": rank_of(q["evidence_sentence"], docs) or "",
            "phrase_rank": rank_of(q["key_phrase"], docs) or "",
            "supported_manual": "",   # you fill this in: yes / no
            "retrieval_s": round(retrieved - start, 3),
            "llm_s": round(done - retrieved, 3),
            "error": error,
            "chunks": "\n---\n".join(docs),
        })
        print(q["id"], "|", error or answer)
        if n < len(questions) - 1:
            time.sleep(SLEEP_SECONDS)

    RESULTS.parent.mkdir(exist_ok=True)
    with RESULTS.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    yes = [r for r in rows if r["answerable"]]
    no = [r for r in rows if not r["answerable"]]
    print("\n--- Baseline summary ---")
    print(f"Evidence in top 3:     {sum(bool(r['evidence_rank']) for r in yes)}/{len(yes)}")
    print(f"Evidence ranked first: {sum(r['evidence_rank'] == 1 for r in yes)}/{len(yes)}")
    print(f"Correctly refused:     {sum(r['refused'] is True for r in no)}/{len(no)}")
    print(f"Wrongly refused:       {sum(r['refused'] is True for r in yes)}/{len(yes)}")
    print(f"Errors:                {sum(bool(r['error']) for r in rows)}")
    print(f"Saved to {RESULTS}")


if __name__ == "__main__":
    main()
