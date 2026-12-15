# Day 21 - Advanced FastAPI & Async Programming

The Day 17 RAG API, upgraded: a synchronous **V1** (the original), an asynchronous **V2**, background indexing
with job tracking, middleware, dependency injection, one error format, concurrency limits, and a benchmark.

* API reference: `API_DOCUMENTATION.md`
* Results: `reports/benchmark_report.md`, `reports/comparison_table.md`, `reports/benchmark_results.csv`
* Day 17 files are kept: the original tests (now run against `/v1`), `reports/testing_report.md`, the calibration and
  Day 16 comparison scripts.

## Files
| File | What it does |
|---|---|
| `main.py` | App set-up, start-up/shut-down, error format, `/health`, `/documents` |
| `routes_v1.py` | `/v1/upload`, `/v1/ask` (synchronous, `def`) |
| `routes_v2.py` | `/v2/upload`, `/v2/ask`, `/v2/jobs/{id}` (asynchronous) |
| `pipeline.py` | The steps V1 and V2 share (validate, extract, chunk, retrieve, build replies) |
| `rag_core.py` | The Day 16 RAG logic, plus an async Groq client |
| `validation.py` | File checks (unchanged from Day 17) |
| `dependencies.py` | `Depends` providers: settings, LLM service (real or fake), limiter, database, job registry |
| `jobs.py` | In-memory job registry (also protects documents during indexing and deleting) |
| `middleware.py` | Request ID, timing, logging for every request |
| `schemas.py` | Request and response models |
| `benchmarks/` | `load_test.py`, `upload_test.py`, `make_table.py` |
| `practice/` | The small blocking / async experiments |
| `tests/` | `test_api.py` (V1, from Day 17) and `test_v2.py` (V2, jobs, middleware, limits) |

## Run
```
python -m uvicorn main:app --port 8000
```
Open http://127.0.0.1:8000/docs. Use one server process (no `--workers`).

## Test
```
python -m pytest -v                  # everything (live tests need GROQ_API_KEY)
python -m pytest -v -m "not live"    # offline only
```

## Benchmark (the same steps for V1 and V2; one server at a time)
Window 1:
```
set FAKE_LLM_DELAY=0.65
set REQUEST_LOG=0
python -m uvicorn main:app --port 8000 --no-access-log
```
Upload the handbook once (`POST /v1/upload` in `/docs`). Window 2:
```
python benchmarks\load_test.py --label v1 --path /v1/ask --pid <server pid>
```
Stop the server, start it again with the same settings, then:
```
python benchmarks\load_test.py --label v2 --path /v2/ask --pid <server pid>
python benchmarks\make_table.py
```
Upload comparison: `python benchmarks\upload_test.py`. Small real-Groq run (no `FAKE_LLM_DELAY`, with `set GROQ_MAX_RETRIES=0`):
`python benchmarks\load_test.py --real --label v1 --path /v1/ask --pid <pid>` (same for v2).
