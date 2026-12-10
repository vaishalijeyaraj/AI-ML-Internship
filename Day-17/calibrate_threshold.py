"""
Step 5 of the build: find out how far (cosine distance) the closest chunk is for answerable
vs unanswerable questions, so you can choose a relevance threshold from DATA, not a guess.

It builds a temporary in-memory index of your handbook with the SAME functions the API uses.
It does not touch the API's chroma_store.

Run (needs your Day 16 files in this folder):
    python calibrate_threshold.py
    python calibrate_threshold.py --handbook public_counsel_employee_handbook_RAG.txt --questions test_questions.json
"""
import argparse
import json
from pathlib import Path

import chromadb

import rag_core

ap = argparse.ArgumentParser()
ap.add_argument("--handbook", default="public_counsel_employee_handbook_RAG.txt")
ap.add_argument("--questions", default="test_questions.json")
args = ap.parse_args()

text = rag_core.clean_text(Path(args.handbook).read_text(encoding="utf-8"))
questions = json.loads(Path(args.questions).read_text(encoding="utf-8"))
chunks = rag_core.chunk_text(text, rag_core.CHUNK_SIZE, rag_core.OVERLAP_RATIO)
print(f"Handbook: {len(text)} characters -> {len(chunks)} chunks of {rag_core.CHUNK_SIZE}")

col = chromadb.EphemeralClient().get_or_create_collection("calibration", metadata={"hnsw:space": "cosine"})
rag_core.add_chunks(col, [f"c{i}" for i in range(len(chunks))], chunks,
                    [{"chunk": i} for i in range(len(chunks))])

print(f"\n{'id':5s} {'answerable':10s} {'top1':>6s} {'top2':>6s} {'top3':>6s}  evidence in top3?")
rows = []
for q in questions:
    docs, _, dists = rag_core.retrieve(col, q["question"], k=3)
    hit = any(q["evidence_sentence"] in d for d in docs) if q["answerable"] else None
    rows.append((q["id"], q["answerable"], dists))
    print(f"{q['id']:5s} {str(q['answerable']):10s} " + " ".join(f"{d:6.3f}" for d in dists)
          + f"  {'' if hit is None else hit}")

ans = [d[0] for _, a, d in rows if a]
una = [d[0] for _, a, d in rows if not a]
print(f"\nAnswerable   top1 distance: min {min(ans):.3f}  max {max(ans):.3f}")
print(f"Unanswerable top1 distance: min {min(una):.3f}  max {max(una):.3f}")
if max(ans) < min(una):
    mid = round((max(ans) + min(una)) / 2, 2)
    print(f"\nThere IS a gap. A cut-off near {mid} separates these questions.")
    print(f"Put RELEVANCE_THRESHOLD={mid} in your .env, then run the borderline tests.")
else:
    print("\nThe two groups OVERLAP, so no clean cut-off exists on this data.")
    print(f"Options: leave RELEVANCE_THRESHOLD empty (off) and rely on the LLM saying \"I don't know\","
          f"\nor set it just above {max(ans):.2f} knowing some unanswerable questions will still reach the LLM.")
print("\nRemember: this is distance, not confidence, and it only fits THIS handbook and these questions.")
