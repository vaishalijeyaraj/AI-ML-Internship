"""
make_table.py  -  turns reports/benchmark_results.csv into the performance comparison table.
Each cell is the MEDIAN of the runs for that label and concurrency level.

Usage:  python benchmarks/make_table.py
Writes: reports/comparison_table.md   (and prints it)
"""
import csv
import statistics
from collections import defaultdict

rows = list(csv.DictReader(open("reports/benchmark_results.csv")))
groups = defaultdict(list)
for r in rows:
    groups[(r["label"], int(r["concurrency"]))].append(r)


def med(rs, key):
    vals = [float(r[key]) for r in rs if r[key] != ""]
    return statistics.median(vals) if vals else None


def fmt(v, digits=0):
    return "-" if v is None else f"{v:.{digits}f}"


labels = [l for l in ("baseline", "v1_fake", "v2_fake") if any(k[0] == l for k in groups)]
display_labels = {"baseline": "baseline", "v1_fake": "V1", "v2_fake": "V2"}
levels = sorted({k[1] for k in groups})
lines = ["| At once | Version | Avg ms | P50 ms | P95 ms | P99 ms | Req/s | Errors | /health max ms | CPU % | Mem MB |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
for level in levels:
    for label in labels:
        rs = groups.get((label, level))
        if not rs:
            continue
        errors = sum(int(r["errors"]) for r in rs)
        lines.append(f"| {level} | {display_labels[label]} | {fmt(med(rs, 'avg_ms'))} | {fmt(med(rs, 'p50_ms'))} | "
                     f"{fmt(med(rs, 'p95_ms'))} | {fmt(med(rs, 'p99_ms'))} | {fmt(med(rs, 'req_per_s'), 1)} | "
                     f"{errors} | {fmt(med(rs, 'health_max_ms'))} | {fmt(med(rs, 'cpu_avg_pct'))} | "
                     f"{fmt(med(rs, 'mem_peak_mb'))} |")
table = "\n".join(lines)
open("reports/comparison_table.md", "w").write(table + "\n")
print(table)
