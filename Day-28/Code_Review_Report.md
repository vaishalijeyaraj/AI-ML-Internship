# Code Review Report: Day 20 Data Analyzer

**Author:** Vaishali J  
**Date:** 23 December 2026  
**Review type:** Self-review  
**Baseline:** tag `day28-baseline`

## 1. Introduction

This report reviews one feature built earlier in the internship, records its weaknesses before any code change, and then documents the improvements.

## 2. Feature Reviewed

`Day-20/tools/data_analyzer.py`: calculates describe, sum, average, min, max and group totals for CSV files in the data folder. The assistant calls it as a tool.

## 3. Initial Code Review

**Already handled well:** only CSV files inside the data folder are allowed, file read errors are caught, tab-separated files work, and skipped rows are counted.

## 4. Identified Issues

| ID | Issue | Area | Evidence | Planned fix |
|---|---|---|---|---|
| F1 | `group_sum` returns only the top 20 groups without saying so | Error handling | 25 groups in, 20 returned, no warning | Keep the limit, but return `total_groups` and `truncated`; tell the model to mention it |
| F2 | `sum` shows floating-point noise | Readability of output | 0.1 + 0.2 returned `0.30000000000000004` | Round sums and group totals to 10 decimal places |
| F3 | One function validates, reads and calculates | Modularity | Code inspection | Split into small helper functions |
| F4 | No docstrings | Documentation | Code inspection | Document the tool and its helpers |
| F5 | Vague names such as `answer`, `names`, `pairs` | Naming | Code inspection | Use descriptive names |
| F6 | The test prints results but checks nothing | Testing | No `assert` statements | Add assertions |

**Checked, not an issue:** a file name containing a null character returned `File not found` on the development machine, so no change is planned.

## 5. Improvements Made

_To be completed after the changes._

## 6. Testing and Validation

Baseline outputs are saved in `Day-28/Evidence/`. Results after the changes: _to be completed._

## 7. Git Commit Details

_To be completed._

## 8. Conclusion

_To be completed._
