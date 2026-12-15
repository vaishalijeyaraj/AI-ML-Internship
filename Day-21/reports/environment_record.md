# Day 21 Benchmark Environment and Run Record

## Benchmark environment

The benchmark was performed on the user's Windows laptop with the Day 21 merged project and its configured Python environment.

| Item | Recorded value |
|---|---|
| OS | Windows-11-10.0.26300-SP0 |
| CPU identifier | Intel64 Family 6 Model 154 Stepping 3, GenuineIntel |
| Logical cores | 16 |
| RAM | 7.7 GB |
| Python | 3.13.17 |
| FastAPI | 0.166.0 |
| Uvicorn | 0.56.0 |
| ChromaDB | 1.5.9 |
| Groq SDK | 1.7.0 |
| sentence-transformers | 6.3.0 |
| HTTPX | 0.28.1 |

## Load benchmark configuration

- API server: one Uvicorn process, without `--workers` or `--reload`.
- Benchmark endpoints: `/v1/ask` and `/v2/ask`.
- Concurrency levels: 1, 10, 50, and 100.
- Repetitions: three runs per endpoint and concurrency level.
- Fake LLM response: `FAKE ANSWER`.
- Fake LLM delay during the benchmark server run: 1.0 second.
- The fake mode was verified by the benchmark warm-up expecting `FAKE ANSWER`.
- Results were appended to `reports/benchmark_results.csv`.
- The comparison table was generated in `reports/comparison_table.md`.

## Upload benchmark

- File: `test_files/large_100_pages.pdf`
- Fresh uploads: three per API version.
- V1 measured upload response and indexing completion.
- V2 measured initial acknowledgement and time until the document became searchable.
- Results were recorded in `reports/benchmark_upload.csv`.

## Important environment snapshot note

The original `reports/environment.txt` records `FAKE_LLM_DELAY (this window): None`. That file is a separate environment snapshot and does not represent the benchmark server's active setting. The benchmark server was explicitly started with `FAKE_LLM_DELAY=1`, and the fake-mode benchmark ran against that server.

## Results status

The Day 21 V1/V2 benchmarks and the 100-page upload benchmark have now been run on the target laptop. The older ZIP-inspection note that results were unmeasured refers to the earlier static/offline inspection environment, not these later laptop runs.
