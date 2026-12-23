# Code Review Report: Day 20 Data Analyzer

**Author:** Vaishali J  
**Date:** 23 December 2026  
**Review type:** Self-review  
**Baseline:** tag `day28-baseline` (commit `ee00625`)  
**Branch:** `day28/code-quality-improvements`  
**Pull Request:** [LINK](https://github.com/vaishalijeyaraj/AI-ML-Internship/pull/1)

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

| ID | Improvement | Commit |
|---|---|---|
| F1 | `group_sum` still returns at most 20 groups, and now reports `total_groups` and `truncated`. The tool description tells the model to mention it | `42fff61` |
| F2 | Sums and group totals are rounded to 10 decimal places | `42fff61` |
| F3 | Reading, column matching, describing, grouping and calculating are separate functions | `42fff61` |
| F4 | Docstrings added | `42fff61` |
| F5 | Clearer names, such as `numbered_rows` and `missing_counts` | `42fff61` |
| F6 | Assertion-based tests added | `42fff61` |
| R1 | Found in self-review of the PR: catching every `ValueError` could show raw Python messages. Added `AnalyzerError` for expected errors and a generic message for unexpected ones, with a test | `c8476a8` |

## 6. Testing and Validation

| Check | Before | After |
|---|---|---|
| Groups returned from 25 | 20, no warning | 20, with `total_groups` and `truncated` |
| Sum of 0.1 and 0.2 | `0.30000000000000004` | `0.3` |
| Data analyzer test | Printed results only | All assertion checks passed |
| Agent safety checks | Completed | Completed |

A live run after commit `42fff61` selected `group_sum` and returned the correct totals. It was not repeated after `c8476a8`. Evidence is in `Day-28/Evidence/`.

**Limitations observed**

- The model added a `$` sign, although the data names no currency.
- The model did not mention the one skipped row.
- When `truncated` is true, mentioning it depends on the model following the instruction. This was not tested live.
- Weather and web search tests were not run, as their code was not changed.

## 7. Git Commit Details

| Commit | Message |
|---|---|
| `f6cb238` | docs(day28): record initial code review and baseline results |
| `42fff61` | refactor(day20): improve data analyzer and fix silent group truncation |
| `ad8c25f` | test(day28): add after-change evidence |
| `c8476a8` | fix(day20): hide unexpected error messages after self-review |

## 8. Conclusion

The Data Analyzer now reports when results are cut short, shows cleaner totals, is split into documented functions and has tests that can fail. The self-review found one further weakness, which was fixed before merging. This exercise was done by one person, so it practised the pull request workflow but not review by a teammate.