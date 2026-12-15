"""
upload_test.py  -  compares uploading a big PDF through /v1/upload and /v2/upload.

V1 replies only when the document is fully indexed.
V2 replies "accepted" at once; indexing finishes later. So we measure two times for V2:
  ack_s       = time until the reply arrives
  complete_s  = time until the job says "completed" (the document is searchable)

Usage (server running, any FAKE_LLM_DELAY setting):
  python benchmarks/upload_test.py
  python benchmarks/upload_test.py --file test_files/large_50_pages.pdf
"""
import argparse, csv, os, statistics, time
from datetime import datetime

import httpx

ap = argparse.ArgumentParser()
ap.add_argument("--file", default="test_files/large_100_pages.pdf")
ap.add_argument("--url", default="http://127.0.0.1:8000")
ap.add_argument("--runs", type=int, default=3)
args = ap.parse_args()

rows = []
with httpx.Client(base_url=args.url, timeout=300) as c:
    for version in ("v1", "v2"):
        for run in range(1, args.runs + 1):
            with open(args.file, "rb") as f:
                t0 = time.perf_counter()
                r = c.post(f"/{version}/upload", files={"file": (os.path.basename(args.file), f)})
                ack = time.perf_counter() - t0
            if r.status_code not in (200, 202):
                raise SystemExit(f"{version} upload failed: {r.status_code} {r.text}")
            body = r.json()
            if r.status_code == 200 and body.get("duplicate"):
                raise SystemExit("File already indexed. Delete it first (DELETE /documents/{doc_id}) and run again.")
            complete = ack
            if version == "v2":
                while True:
                    job = c.get(body["status_url"]).json()
                    if job["status"] != "processing":
                        break
                    time.sleep(0.05)
                complete = time.perf_counter() - t0
                if job["status"] != "completed":
                    raise SystemExit(f"v2 job failed: {job}")
            rows.append({"time": datetime.now().isoformat(timespec="seconds"), "version": version, "run": run,
                         "ack_s": round(ack, 2), "complete_s": round(complete, 2)})
            print(rows[-1])
            while c.delete(f"/documents/{body['doc_id']}").status_code == 409:   # wait until the job has really ended
                time.sleep(0.1)

os.makedirs("reports", exist_ok=True)
out = "reports/benchmark_upload.csv"
new_file = not os.path.exists(out)
with open(out, "a", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    if new_file:
        w.writeheader()
    w.writerows(rows)

print()
for v in ("v1", "v2"):
    sel = [r for r in rows if r["version"] == v]
    print(f"{v}: reply after {statistics.median(r['ack_s'] for r in sel):.2f} s (median), "
          f"searchable after {statistics.median(r['complete_s'] for r in sel):.2f} s")
