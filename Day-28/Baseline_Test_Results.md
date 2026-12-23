# Baseline Test Results

Recorded on the original code (tag `day28-baseline`) on 23 December 2026. Full outputs are in `Evidence/`.

| Check | Result | Evidence file |
|---|---|---|
| Data analyzer test | Sample results printed; no assertions | `baseline_data_analyzer.txt` |
| Agent safety checks | Completed: unknown tool, bad JSON, missing argument, call limit, repeated failure | `baseline_agent.txt` |
| 25 groups | Only 20 returned, with no warning | `baseline_probe.txt` |
| Sum of 0.1 and 0.2 | `0.30000000000000004` | `baseline_probe.txt` |
| Null character in file name | `File not found` | `baseline_probe.txt` |
