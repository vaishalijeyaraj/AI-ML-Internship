# Day 21 Verification Notes

## 1. Earlier ZIP inspection (historical)

The supplied `Day-21-update.zip` was initially reviewed in a separate inspection environment. That review covered project structure, static syntax, and an attempted offline test run.

At that time:
- `python -m compileall -q .` completed successfully.
- The inspection environment did not have ChromaDB installed, so the full API test suite could not run there.
- V1/V2 benchmark results had not yet been collected.
- The notes correctly recorded that the ZIP inspection alone did not establish successful runtime testing or measured performance.

These statements describe the earlier inspection stage only. They are not the final project status.

## 2. Final merged project verification on the user's laptop

The original Day 21 folder was used as the base. The V2 implementation and supporting files were integrated, while the original private `.env`, lock file, and existing evidence were preserved.

The merged project was tested in the user's configured environment.

### Automated tests

Command:

`python -m pytest -v -m "not live"`

Final reported result:

- 57 passed
- 0 failed
- 7 deselected

The 7 deselected tests were not run in this invocation and are not described as passed.

### Load benchmark

V1 `/v1/ask` and V2 `/v2/ask` were benchmarked with fake LLM mode at concurrency 1, 10, 50, and 100, with three runs at each level.

- All recorded V1 and V2 benchmark runs had 0 errors.
- V2 showed higher throughput at concurrency 50 and 100.
- V2 showed lower median average latency at concurrency 50 and 100.
- V2 improved sampled `/health` responsiveness at concurrency 50 and 100, though health latency remained noticeable at concurrency 100.
- V2 used more peak memory at higher concurrency.

Detailed results are in `reports/benchmark_results.csv`, `reports/comparison_table.md`, and `reports/benchmark_report.md`.

### Large-document upload benchmark

Three fresh uploads of `test_files/large_100_pages.pdf` were measured per API version.

- V1 median acknowledgement/indexing completion: 1.38 seconds.
- V2 median acknowledgement: 0.02 seconds.
- V2 median searchable completion: 1.43 seconds.

Detailed results are in `reports/benchmark_upload.csv` and `reports/benchmark_report.md`.

## 3. Verification conclusion

The merged implementation has passed the reported automated test run and the documented V1/V2 load and upload benchmarks on the user's laptop.

The earlier offline ZIP inspection remains useful as a historical static review, but its unmeasured benchmark and missing-dependency statements must not be used as the final runtime status.

This verification does not establish production-scale capacity, multi-worker job persistence, or behavior under arbitrary concurrent upload workloads.
