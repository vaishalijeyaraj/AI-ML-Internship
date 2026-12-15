# Day 21 – Async RAG API Testing and Verification Report

**Project:** Production RAG API – Synchronous vs Asynchronous Implementation  
**Author:** Vaishali J  
**Date:** 15 December 2026  
**Status:** Implementation and primary testing completed; final documentation review in progress

---

## 1. Overview

Day 21 extends the existing production-style RAG API from Day 17 by introducing synchronous and asynchronous API implementations and comparing their behavior under increasing request concurrency.

The project retains the original RAG functionality while improving how the API handles concurrent requests and document uploads.

The main objectives were:

- Preserve the existing RAG retrieval and answer-generation behavior.
- Provide synchronous V1 and asynchronous V2 API endpoints.
- Move expensive blocking operations out of the asynchronous event loop.
- Support background document indexing with job-status tracking.
- Add request validation, error handling, cleanup, logging, and concurrency controls.
- Test the implementation and compare V1 and V2 under the same workload.

The project was tested using automated API tests, load benchmarks, and a large-document upload benchmark.

## 2. Architecture

### 2.1 V1 – Synchronous API

V1 provides synchronous endpoints:

- `POST /v1/ask`
- `POST /v1/upload`

The request follows the standard RAG pipeline. Blocking operations execute through FastAPI's synchronous request handling.

### 2.2 V2 – Asynchronous API

V2 provides asynchronous endpoints:

- `POST /v2/ask`
- `POST /v2/upload`
- `GET /v2/jobs/{id}`

The ask endpoint uses asynchronous Groq calls. Blocking embedding and retrieval operations are moved to a worker thread pool to avoid blocking the event loop.

The upload endpoint accepts the request and starts document indexing in the background. The caller receives a job identifier and can check the indexing status through the job endpoint.

### 2.3 Shared RAG pipeline

V1 and V2 use a shared RAG core to keep the underlying retrieval and answer-generation behavior consistent.

The pipeline includes:

1. Document validation and text extraction.
2. Text chunking and metadata creation.
3. MiniLM embedding generation.
4. ChromaDB vector storage and retrieval.
5. Top-k relevant chunk selection.
6. Prompt construction.
7. Groq LLM answer generation.
8. Answer and source information returned to the API caller.

The comparison focuses on API execution and concurrency behavior rather than changing the underlying RAG method.

## 3. Test Environment

| Item | Value |
|---|---|
| Operating System | Windows |
| Python | 3.13.17 |
| pytest | 9.2.0 |
| RAM | 8 GB |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| LLM Provider | Groq |
| Benchmark Mode | Fake LLM with configurable delay |
| Fake LLM Delay | 1.0 second |
| API Server | Uvicorn |
| Test Framework | pytest |

The fake LLM mode was used for repeatable performance comparisons without making the benchmark dependent on variable external LLM response times.

## 4. Functional and Automated Testing

The merged project test suite was executed using:

`python -m pytest -v -m "not live"`

### Final test result

| Result | Count |
|---|---:|
| Passed | 57 |
| Failed | 0 |
| Deselected | 7 |

**All 57 tests selected for this run passed.**

The 7 deselected tests were not included in this test execution and are not counted as passed.

The test suite covers the merged implementation, including V1 and V2 API behavior, validation, error handling, document handling, and asynchronous execution.

### Key verified behaviors

- V1 and V2 ask endpoints return valid responses.
- API validation and error handling work as expected.
- The shared RAG pipeline can retrieve relevant document passages.
- V2 background upload and job-status behavior are covered by tests.
- Cleanup and document handling protections are covered by tests.
- The health endpoint remains responsive during concurrent V2 question requests in the successful final test run.

## 5. Load Benchmark Methodology

The V1 and V2 ask endpoints were benchmarked using the same environment and fake LLM configuration.

The benchmark was performed at four concurrency levels:

- 1 request at a time
- 10 concurrent requests
- 50 concurrent requests
- 100 concurrent requests

Three runs were recorded at each concurrency level for V1 and V2.

The benchmark captured:

- Average response latency
- P50 latency
- P95 latency
- P99 latency where enough requests were available
- Throughput in requests per second
- Error count
- Maximum observed health endpoint latency
- Average CPU usage
- Peak memory usage

The results were saved in:

`reports/benchmark_results.csv`

The generated comparison table was saved in:

`reports/comparison_table.md`

## 6. V1 vs V2 Benchmark Results

The following table shows the median values across the three benchmark runs at each concurrency level.

| Concurrent Requests | Version | Avg Latency (ms) | P50 (ms) | P95 (ms) | P99 (ms) | Req/s | Errors | Health Max (ms) | CPU % | Memory (MB) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | V1 | 1026 | 1025 | 1036 | - | 1.0 | 0 | 13 | 218 | 100 |
| 1 | V2 | 1036 | 1035 | 1049 | - | 1.0 | 0 | 14 | 220 | 103 |
| 10 | V1 | 1044 | 1032 | 1112 | 1143 | 9.6 | 0 | 18 | 565 | 131 |
| 10 | V2 | 1102 | 1099 | 1159 | 1172 | 9.0 | 0 | 49 | 379 | 136 |
| 50 | V1 | 1390 | 1294 | 1838 | 2644 | 34.3 | 0 | 1030 | 845 | 210 |
| 50 | V2 | 1173 | 1105 | 1735 | 1768 | 40.8 | 0 | 170 | 890 | 240 |
| 100 | V1 | 2672 | 2727 | 3374 | 4125 | 34.6 | 0 | 2405 | 722 | 489 |
| 100 | V2 | 1550 | 1377 | 2181 | 2320 | 60.3 | 0 | 616 | 859 | 534 |

## 7. Benchmark Observations

### 7.1 Low concurrency

At concurrency 1, V1 and V2 showed similar latency and throughput.

V2 does not provide a major performance advantage for a single request because the main benefit of asynchronous execution appears when requests overlap.

At concurrency 10, V1 showed slightly higher throughput and lower average latency in this particular benchmark.

### 7.2 Medium concurrency

At concurrency 50:

- V1 median throughput was 34.3 requests/second.
- V2 median throughput was 40.8 requests/second.
- V2 showed approximately 19% higher throughput.
- V2 also showed lower median average latency and lower maximum health endpoint latency.

This indicates improved handling of overlapping requests under the tested workload.

### 7.3 High concurrency

At concurrency 100:

- V1 median throughput was 34.6 requests/second.
- V2 median throughput was 60.3 requests/second.
- V2 showed approximately 74% higher throughput.
- V2 average latency was approximately 42% lower.
- V2 maximum observed health endpoint latency was 616 ms compared with 2405 ms for V1.

V2 also used more memory at this concurrency level, approximately 534 MB compared with 489 MB for V1.

### 7.4 Errors

No errors were recorded in the V1 or V2 fake-LLM load benchmark runs.

The results suggest that V2 handles high request concurrency more effectively in this test environment, while using somewhat more memory.

## 8. Upload Benchmark – 100-Page PDF

The upload benchmark used:

`test_files/large_100_pages.pdf`

Three fresh uploads were measured for each API version.

For V1, the upload request waits for document indexing to complete.

For V2, the API acknowledges the upload quickly, while indexing continues in the background. The benchmark records both acknowledgement time and the time until the document becomes searchable.

| Version | Median Acknowledgement (s) | Median Searchable Completion (s) |
|---|---:|---:|
| V1 | 1.38 | 1.38 |
| V2 | 0.02 | 1.43 |

### Observations

- V1 acknowledgement and indexing completion happen within the same request.
- V2 acknowledges the upload in approximately 20 ms.
- V2 indexing takes approximately 1.43 seconds until the document becomes searchable.
- The measured indexing completion time was similar between the two implementations.
- V2 provides a much faster initial acknowledgement by separating request acceptance from indexing completion.

The V2 completion measurement includes job-status polling overhead.

## 9. Overall Findings

The testing and benchmarks demonstrated the following:

- The merged implementation passed all 57 tests selected in the final automated test run.
- V1 and V2 both completed the benchmark workload without recorded errors.
- V2 showed improved throughput at concurrency 50 and 100.
- V2 reduced maximum observed health endpoint latency under the tested high-concurrency workload.
- V2 upload acknowledgement was significantly faster for the tested 100-page PDF.
- The shared RAG core preserves a common retrieval and answer-generation pipeline between the two API versions.
- The asynchronous design improves request handling under overlapping workloads, but does not eliminate all latency or resource constraints.

## 10. Limitations

The following limitations apply to the current implementation and testing:

- Benchmarks were conducted on a single laptop and are not representative of a production server cluster.
- The benchmark client and API server shared the same machine, so client-side CPU load may have influenced results.
- The fake LLM delay was fixed at one second; real Groq latency varies.
- Real LLM performance can be affected by network conditions and API rate limits.
- The benchmark used three runs at each concurrency level.
- P99 values at concurrency 10, 50, and 100 are based on limited sample sizes compared with a long-running production load test.
- The upload benchmark used three fresh uploads of one 100-page PDF.
- Concurrent upload throughput and substantially larger documents were not benchmarked.
- The in-memory job registry loses job information if the server restarts.
- The current job architecture is designed for a single Uvicorn worker; multiple workers would require shared job state.
- Thread-pool operations cannot always be cancelled reliably once started.
- V2 still showed noticeable health endpoint latency at concurrency 100.
- Memory usage was higher for V2 in the high-concurrency benchmark.
- The benchmark results do not establish production capacity or guarantee behavior under arbitrary workloads.

## 11. Conclusion

Day 21 successfully extends the existing RAG API with synchronous V1 and asynchronous V2 implementations, background document indexing, job-status tracking, and supporting validation and error-handling mechanisms.

The automated test run completed with 57 passed tests and 7 deselected tests.

The benchmark results indicate that V2 provides better throughput and lower observed latency at higher concurrency levels in the tested environment. Its background upload design also provides a much faster initial acknowledgement while indexing continues.

The project demonstrates the practical difference between synchronous and asynchronous API execution, while retaining the existing RAG retrieval and answer-generation pipeline.

**Final status:** Implementation, automated testing, load benchmarking, and large-document upload benchmarking completed. Final report and documentation review remain.
