"""
Day 16 vs Day 17: sends the same handbook and the same questions through the running API
and compares with your Day 16 results.csv (the rows for chunk size 1000).

1. Start the API:      uvicorn main:app
2. In another terminal: python compare_with_day16.py
Needs in this folder: the handbook .txt, test_questions.json and (optional) Day 16 results.csv.
Writes api_results.csv.
"""
import argparse
import json
import time
from pathlib import Path

import pandas as pd
import requests

ap = argparse.ArgumentParser()
ap.add_argument("--url", default="http://127.0.0.1:8000")
ap.add_argument("--handbook", default="public_counsel_employee_handbook_RAG.txt")
ap.add_argument("--questions", default="test_questions.json")
ap.add_argument("--day16", default="results.csv")
ap.add_argument("--sleep", type=float, default=12, help="seconds between questions (Groq rate limits)")
args = ap.parse_args()

questions = json.loads(Path(args.questions).read_text(encoding="utf-8"))

with open(args.handbook, "rb") as f:
    up = requests.post(f"{args.url}/v1/upload", files={"file": (Path(args.handbook).name, f)})
print("Upload:", up.status_code, up.json())
doc_id = up.json()["doc_id"]
print(f"API made {up.json().get('chunks')} chunks. Compare with len(all_chunks[1000]) from your Day 16 notebook;"
      " they should be equal (same text, same chunker).\n")

rows = []
for q in questions:
    r = requests.post(f"{args.url}/v1/ask", json={"question": q["question"], "doc_id": doc_id, "top_k": 3})
    body = r.json()
    if r.status_code != 200:
        print(q["id"], "ERROR", r.status_code, body)
        rows.append({"id": q["id"], "answerable": q["answerable"], "answer": f"[HTTP {r.status_code}]"})
        time.sleep(args.sleep)
        continue
    texts = [s["text"] for s in body["sources"]]
    row = {"id": q["id"], "answerable": q["answerable"], "question": q["question"],
           "expected": q["expected_answer"], "answer": body["answer"], "abstained": body["abstained"],
           "top1_distance": body["sources"][0]["distance"], "retrieved": " ||| ".join(texts)}
    if q["answerable"]:
        row["hit_strict"] = int(any(q["evidence_sentence"] in t for t in texts))
        row["hit_phrase"] = int(any(q["key_phrase"] in t for t in texts))
    rows.append(row)
    print(q["id"], "->", body["answer"][:80])
    time.sleep(args.sleep)

api = pd.DataFrame(rows)
api.to_csv("api_results.csv", index=False, encoding="utf-8-sig")

ans = api[api["answerable"] == True]  # noqa: E712
print(f"\nDay 17 API  Hit@3 strict: {ans['hit_strict'].mean():.2f}   phrase: {ans['hit_phrase'].mean():.2f}")

if Path(args.day16).exists():
    d16 = pd.read_csv(args.day16, encoding="utf-8-sig")
    d16 = d16[d16["size"] == 1000].set_index("id")
    print(f"Day 16 (1000 chars) Hit@3 strict: {d16['hit_strict'].mean():.2f}   phrase: {d16['hit_phrase'].mean():.2f}\n")
    print(f"{'id':4s} {'same chunks':12s} {'Day 16 answer':40s} {'Day 17 answer':40s}")
    for _, r in api.iterrows():
        if r["id"] in d16.index and "retrieved" in api.columns and isinstance(r.get("retrieved"), str):
            same = d16.loc[r["id"], "retrieved"] == r["retrieved"]
            print(f"{r['id']:4s} {str(same):12s} {str(d16.loc[r['id'], 'answer'])[:38]:40s} {str(r['answer'])[:38]:40s}")
else:
    print("(No Day 16 results.csv found, so no side-by-side comparison.)")
print("\nSaved api_results.csv")
