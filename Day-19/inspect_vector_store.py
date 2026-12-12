

# %% Part A 
import os
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Dell\Documents\AI-ML-Internship")  # edit if your folders are elsewhere
SKIP = {".venv", "venv", "site-packages", "node_modules", ".git", "__pycache__"}


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        yield Path(dirpath), filenames


print("== Saved Chroma folders (a folder containing chroma.sqlite3) ==")
store_dirs = []
for d, files in walk(ROOT):
    if "chroma.sqlite3" in files:
        size_mb = (d / "chroma.sqlite3").stat().st_size / 1e6
        print(f"  {d}   ({size_mb:.1f} MB)")
        store_dirs.append(d)
if not store_dirs:
    print("  none found -> the Chroma store was in-memory (rebuilt every run)")

print("\n== How your code creates the store ==")
PATTERN = re.compile(
    r"PersistentClient|EphemeralClient|chromadb\.Client\(|persist_directory|FAISS|faiss\.(write|read)_index"
)
hits = []
for d, files in walk(ROOT):
    for f in files:
        if f.endswith((".py", ".ipynb")):
            p = d / f
            try:
                text = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                if PATTERN.search(line):
                    hits.append(f"  {p.relative_to(ROOT)}:{n}: {line.strip()[:130]}")
for h in hits[:60]:
    print(h)
if len(hits) > 60:
    print(f"  ... and {len(hits) - 60} more")

# %% Part B 
from collections import Counter

import chromadb

opened = []  


def inspect_store(path):
    print("=" * 70)
    print("STORE:", path)
    try:
        client = chromadb.PersistentClient(path=str(path))
        names = [c if isinstance(c, str) else c.name for c in client.list_collections()]
    except Exception as e:
        print("  Could not open this store:", type(e).__name__, e)
        return
    if not names:
        print("  no collections inside")
    for name in names:
        try:
            col = client.get_collection(name)
        except Exception as e:
            print(f"  collection '{name}': could not open ({type(e).__name__}: {e})")
            continue
        n = col.count()
        print(f"\n  collection '{name}': {n} chunks | collection metadata = {col.metadata}")
        if n == 0:
            continue
        res = col.get(limit=min(n, 500), include=["documents", "metadatas", "embeddings"])
        docs, metas, emb = res["documents"], res["metadatas"] or [], res["embeddings"]
        dim = len(emb[0]) if emb is not None and len(emb) > 0 else "?"
        lens = [len(d) for d in docs]
        print(f"    embedding dimension: {dim}   (384 is what all-MiniLM-L6-v2 produces)")
        print(f"    chunk length in chars: min {min(lens)}, mean {sum(lens) // len(lens)}, max {max(lens)}")
        keys = Counter(k for m in metas if m for k in m)
        print("    metadata keys:", dict(keys))
        for k in keys:
            vals = Counter(str(m.get(k)) for m in metas if m)
            if len(vals) <= 8:
                print(f"      {k}: {dict(vals)}")
        low = [d.lower() for d in docs]
        hints = {w: sum(w in d for d in low) for w in ["employee", "leave", "self-attention", "transformer"]}
        print("    chunks containing each word:", hints, "(handbook words vs paper words = mixed store?)")
        for i in (0, len(docs) // 2, len(docs) - 1):
            print(f"    sample chunk {i}: {docs[i][:160]!r}")
        opened.append((path, name, col))


for p in store_dirs:
    inspect_store(p)

if not opened:
    print("\nNo saved store could be opened -> we will rebuild a fresh collection from the cleaned handbook.")

# %% Part C 
QUESTIONS = {
    "Q1": ("How long do new employees wait before they can use vacation time?", "However, there is a waiting period of 90 calendar days (from date of hire or eligibility) before the vacation time can be used."),
    "A normal answerable question": ("How many weekly hours make an employee eligible for health insurance?", "All employees classified by Example Company as regularly working at least 30 hours per week and their dependents currently are eligible to participate in Example Company’s medical, dental, and vision insurance plans"),
    "U1": ("How many paid days does the company give for jury duty?", None),
}
PICK = 1  

def search(col, q, k=3):
    try:
        return col.query(query_texts=[q], n_results=k, include=["documents", "distances"])
    except Exception as e:
        print(f"   (query_texts failed: {type(e).__name__}; embedding the query myself)")
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("all-MiniLM-L6-v2")
        return col.query(query_embeddings=model.encode([q]).tolist(), n_results=k,
                         include=["documents", "distances"])


if opened:
    path, name, COL = opened[PICK]
    print(f"Testing collection '{name}' from {path}\n")
    for label, (q, phrase) in QUESTIONS.items():
        if q.startswith("PASTE"):
            print(f"[{label}] skipped (not filled in)\n")
            continue
        r = search(COL, q)
        print(f"[{label}] {q}")
        found = False
        for rank, (doc, dist) in enumerate(zip(r["documents"][0], r["distances"][0]), 1):
            has = bool(phrase) and phrase.lower() in doc.lower()
            found = found or has
            tag = "  <-- evidence here" if has else ""
            print(f"  top{rank}  distance {dist:.3f}{tag}\n        {doc[:140]!r}")
        if phrase:
            print("  RESULT:", "evidence in top 3" if found else "MISS - evidence NOT in top 3")
        print()

# %%
