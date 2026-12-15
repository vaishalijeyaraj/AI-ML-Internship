# Benchmark report: synchronous V1 vs asynchronous V2 `/ask`

## 1. Purpose
Measure the response time of the RAG API's question endpoint before and after implementing asynchronous programming, and explain the differences.

## 2. What was compared
| Label | Endpoint | Description |
|---|---|---|
| baseline | `/ask` (Day 17 code, before any change) | Plain `def`; each request holds a worker thread while it waits |
| V1 | `/v1/ask` | The same behavior after the Day 21 restructuring (middleware, limits, shared pipeline) |
| V2 | `/v2/ask` | `async def`; AsyncGroq with `await`; embedding and search in a worker thread (`run_in_threadpool`) |

V1 and V2 use the same RAG logic (`pipeline.py`, `rag_core.py`): same model, chunks, retrieval, prompt, answer format. Only the way the work is executed differs. Both have the same concurrency limit (`MAX_CONCURRENT_ASK=200`).

## 3. Setup
Windows 11, 16 logical cores, 7.7 GB RAM, Python 3.13.17 (full list in `reports/environment.txt`).
fastapi 0.166.0, uvicorn 0.56.0, chromadb 1.5.9, groq 1.7.0, sentence-transformers 6.3.0, httpx 0.28.1.
One Uvicorn process (no `--workers`, no `--reload`), `--no-access-log`, `REQUEST_LOG=0`.
Document: the Day 16 employee handbook (100 chunks). Question: "How much paid sick leave do employees accrue?"
Relevance threshold off, `top_k` 3.

## 4. Where the time goes (one request, median of 5 runs)
| Step | Median |
|---|---|
| Embedding the question | 13.0 ms |
| Chroma search | 2.6 ms |
| Groq answer | 654.1 ms (387-975) |

Groq is about 98% of a request, and it is waiting, not computing. That is what async can help with.

## 5. Method
- **Fake Groq:** Groq is replaced by a fixed 1.0 s wait so results do not depend on Groq's speed, rate limits or retries. V1 waits with `time.sleep` (like the sync client blocks a thread), V2 with `await asyncio.sleep` (like AsyncGroq). Every answer is checked to be `FAKE ANSWER`, so a run cannot silently use real Groq. Embedding, search, validation, middleware and JSON are all real.
- **Load:** Requests are kept in progress at 1, 10, 50 and 100 at once (a request is sent as soon as another finishes). 100 requests at level 1, 500 at the others. A 10-request warm-up is not recorded. Each level is run 3 times; tables show the median of the 3 runs. V1 and V2 are run one after the other, never together.
- **Recorded:** Average, P50, P95, P99 latency (only with 500 requests), requests per second, errors, the slowest `/health` reply sampled every 0.5 s during the run, server CPU % (100% = one core) and peak memory.
- **Real Groq:** A small separate run (10 sequential and 10 requests, 5 at once) with `GROQ_MAX_RETRIES=0` so rate limits show up as errors instead of slow replies.
- **Upload:** `/v1/upload` vs `/v2/upload` was tested using `test_files/large_100_pages.pdf`. Three fresh uploads were measured per endpoint, recording acknowledgement time and time until the document became searchable. V1 completes indexing before replying; V2 returns an acknowledgement and indexes in the background.

## 6. Baseline (Day 17 code, before the change)
Measured on this laptop; 0 errors in all 12 runs.

| At once | Avg ms | P50 ms | P95 ms | P99 ms | Req/s | /health max ms | CPU % | Mem MB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 671 | 669 | 681 | - | 1.5 | 14 | 316 | 83 |
| 10 | 691 | 677 | 755 | 776 | 14.3 | 15 | 766 | 103 |
| 50 | 998 | 943 | 1248 | 1809 | 47.8 | 652 | 963 | 183 |
| 100 | 1925 | 1891 | 2383 | 3127 | 47.0 | 1825 | 851 | 405 |

Reading: up to 10 at once the API is as fast as one Groq wait. Throughput stops growing near 47 requests per second: with 50 or 100 in progress, requests queue for the 40 worker threads. `/health` also needs a thread, so it slows to 1.8 s at 100 at once.

## 7. Results: V1 vs V2

All V1 and V2 fake-Groq benchmark runs completed with 0 errors. Each load level was run three times; the table shows the median result across those runs.

| At once | Version | Avg ms | P50 ms | P95 ms | P99 ms | Req/s | /health max ms | CPU % | Mem MB |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | V1 | 1025.9 | 1024.8 | 1036.2 | - | 1.0 | 13.4 | 218.1 | 99.5 |
| 1 | V2 | 1035.8 | 1035.2 | 1048.8 | - | 1.0 | 14.2 | 219.7 | 103.4 |
| 10 | V1 | 1043.6 | 1031.9 | 1111.6 | 1142.7 | 9.6 | 17.5 | 565.4 | 130.9 |
| 10 | V2 | 1101.7 | 1099.3 | 1158.7 | 1172.2 | 9.0 | 49.2 | 378.7 | 136.2 |
| 50 | V1 | 1389.5 | 1293.5 | 1838.5 | 2643.7 | 34.3 | 1029.5 | 845.0 | 209.8 |
| 50 | V2 | 1173.0 | 1105.1 | 1734.6 | 1768.3 | 40.8 | 169.6 | 890.2 | 240.0 |
| 100 | V1 | 2671.6 | 2727.4 | 3373.6 | 4125.3 | 34.6 | 2404.9 | 721.9 | 488.6 |
| 100 | V2 | 1549.8 | 1376.7 | 2181.1 | 2319.9 | 60.3 | 616.1 | 858.8 | 533.6 |

## 8. Observations

- **At low concurrency (1–10):** V1 and V2 have similar response times. V2 does not show a throughput advantage at these levels; at concurrency 10, V2 throughput was 9.0 requests/s compared with V1's 9.6.
- **At concurrency 50:** V2 reached 40.8 requests/s compared with V1's 34.3, approximately 19% higher throughput. V2's median average latency was also lower (1173.0 ms vs 1389.5 ms). The maximum sampled `/health` latency fell from about 1.03 s in V1 to 170 ms in V2.
- **At concurrency 100:** V2 reached 60.3 requests/s compared with V1's 34.6, approximately 74% higher throughput. V2's median average latency was about 42% lower (1549.8 ms vs 2671.6 ms). `/health` max latency also improved from 2404.9 ms to 616.1 ms, although it was still noticeably delayed under this heavy load.
- **Latency distribution:** At concurrency 50 and 100, V2 had lower P95 and P99 latency than V1. This suggests fewer very slow requests in the measured runs, although the benchmark is limited to this machine and workload.
- **CPU and memory:** V2 used more peak memory at concurrency 50 and 100. CPU readings were high for both implementations, consistent with the real embedding and search work still consuming CPU. Async removes thread blocking while waiting for Groq; it does not make CPU-heavy embedding or retrieval free.
- **Interpretation:** The measurements show that V2 handles higher concurrency more efficiently in this test, particularly at 50 and 100 simultaneous requests. This is an observed result for the current implementation and setup, not a guarantee of the same improvement in production.

Overall, asynchronous V2 improved throughput and reduced request latency under higher concurrent loads in this benchmark. It also improved `/health` responsiveness compared with V1 at concurrency 50 and 100. However, V2 still experienced noticeable health-check delays at concurrency 100 and used more peak memory at higher loads. These results indicate improved concurrency handling, rather than unlimited scalability or elimination of all bottlenecks.

## 9. Upload benchmark results

Three fresh uploads of the 100-page PDF were measured per endpoint.

| Version | Run 1 ack / complete (s) | Run 2 ack / complete (s) | Run 3 ack / complete (s) | Median ack (s) | Median complete (s) |
|---|---:|---:|---:|---:|---:|
| V1 | 1.82 / 1.82 | 1.38 / 1.38 | 1.36 / 1.36 | 1.38 | 1.38 |
| V2 | 0.02 / 1.45 | 0.02 / 1.43 | 0.02 / 1.28 | 0.02 | 1.43 |

V1 waits for indexing to finish before responding. V2 acknowledges quickly and indexes in the background; its searchable-completion time includes job-status polling overhead. These measurements show faster acknowledgement, not a claim that indexing itself became faster.

## 10. Limitations of this benchmark

- One laptop, one document, one question; the fake Groq waits for 1.0 second per request. The separate real-Groq measurement varied from 0.39 to 0.98 s.
- The benchmark client runs on the same machine as the server and competes for CPU.
- Three runs per level; with 500 requests P99 is based on only 5 slow requests.
- Embedding uses many CPU cores (CPU readings above 100% are normal); results can change on a different machine.
- Real-Groq numbers depend on Groq's rate limits at the time of the run.
- The upload benchmark was performed three times per endpoint using a 100-page PDF. Results may differ for larger documents, different file types, or larger numbers of simultaneous uploads.
- The upload benchmark measures acknowledgement and indexing completion, including job-status polling overhead for V2. It does not measure sustained concurrent upload throughput.
