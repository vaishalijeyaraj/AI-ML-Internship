# Practice: blocking vs non-blocking (results on the Day 21 laptop)

Each request waits 2 seconds. Run: `uvicorn blocking_demo:app --app-dir practice --port 8001`, then `python practice\test_demo.py`.

| Test | Time | Why |
|---|---|---|
| `/sync`, 10 requests | 2.1 s | `def` endpoints run in worker threads: ten threads wait side by side |
| `/wrong`, 10 requests | 20.0 s | `async def` + `time.sleep` blocks the event loop: requests go one by one |
| `/async`, 10 requests | 2.0 s | `await asyncio.sleep` frees the event loop while waiting |
| `/sync`, 100 requests | 6.1 s | Only 40 worker threads: 40 + 40 + 20, 2 s each |
| `/async`, 100 requests | 2.2 s | Waiting requests do not occupy a thread |

Lessons applied in V2: never call blocking code directly inside `async def`; await the long wait (Groq);
send the short blocking work (embedding, search) to a worker thread with `run_in_threadpool`.
