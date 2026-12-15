import os
import statistics
import sys
import time

sys.path.insert(0, os.getcwd())   # so Python finds rag_core.py

from dotenv import load_dotenv
load_dotenv()

import rag_core

QUESTION = "How much paid sick leave do employees accrue?"
RUNS = 5

col = rag_core.open_collection(os.getenv("CHROMA_PATH", "./chroma_store"))
rag_core.embed(["warm up"])       # load the model before timing
print("Chunks in store:", col.count())

times = {"embedding": [], "search": [], "groq": []}

for run in range(RUNS):
    t0 = time.perf_counter()
    vector = rag_core.embed([QUESTION])
    t1 = time.perf_counter()
    result = col.query(query_embeddings=vector, n_results=rag_core.TOP_K)
    t2 = time.perf_counter()
    answer = rag_core.ask_llm(QUESTION, result["documents"][0])
    t3 = time.perf_counter()

    times["embedding"].append(t1 - t0)
    times["search"].append(t2 - t1)
    times["groq"].append(t3 - t2)
    print(f"Run {run + 1}: {answer}")
    time.sleep(10)                # stay within Groq's rate limit

for name, values in times.items():
    print(f"{name:10} median {statistics.median(values) * 1000:8.1f} ms   "
          f"min {min(values) * 1000:8.1f}   max {max(values) * 1000:8.1f}")