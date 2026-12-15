"""
load_test.py  -  sends many /ask requests at once and records the results.

Fake mode (default): the server must be started with FAKE_LLM_DELAY set. Every answer must be "FAKE ANSWER",
so the test cannot silently call real Groq.
Real mode (--real): a small run against real Groq; status codes (429 etc.) are counted separately.

Usage (server already running):
  python benchmarks/load_test.py --label v1 --path /v1/ask --pid <server pid>
  python benchmarks/load_test.py --label v2 --path /v2/ask --pid <server pid>
"""
import argparse, asyncio, collections, csv, os, platform, statistics, time
from datetime import datetime
from importlib.metadata import PackageNotFoundError, version

import httpx
import psutil

QUESTION = "How much paid sick leave do employees accrue?"
LEVELS = [(1, 100), (10, 500), (50, 500), (100, 500)]   # (requests in progress at once, total requests)
RUNS = 3
REAL_LEVELS = [(1, 10), (5, 10)]                          # small: Groq has rate limits
REAL_RUNS = 1


async def one_request(client, path, real):
    t0 = time.perf_counter()
    try:
        r = await client.post(path, json={"question": QUESTION})
        status = r.status_code
        ok = status == 200 and (real or r.json()["answer"] == "FAKE ANSWER")
    except httpx.HTTPError:
        status, ok = "error", False
    return time.perf_counter() - t0, ok, status


async def run_level(url, path, concurrency, total, server, real):
    results, health, cpu, mem = [], [], [], []
    todo = iter(range(total))
    stop = asyncio.Event()
    limits = httpx.Limits(max_connections=concurrency, max_keepalive_connections=concurrency)

    async with httpx.AsyncClient(base_url=url, timeout=120, limits=limits) as client, \
               httpx.AsyncClient(base_url=url, timeout=120) as health_client:

        async def worker():
            for _ in todo:
                results.append(await one_request(client, path, real))

        async def monitor():
            server.cpu_percent()
            while True:
                await asyncio.sleep(0.5)
                t0 = time.perf_counter()
                await health_client.get("/health")
                health.append(time.perf_counter() - t0)
                cpu.append(server.cpu_percent())
                mem.append(server.memory_info().rss / 1024 ** 2)
                if stop.is_set():
                    break

        watcher = asyncio.create_task(monitor())
        start = time.perf_counter()
        await asyncio.gather(*(worker() for _ in range(concurrency)))
        elapsed = time.perf_counter() - start
        stop.set()
        await watcher

    good = [t * 1000 for t, ok, _ in results if ok]
    q = statistics.quantiles(good, n=100, method="inclusive") if len(good) > 1 else None
    row = {
        "requests": total,
        "errors": total - len(good),
        "avg_ms": round(statistics.mean(good), 1) if good else "",
        "p50_ms": round(q[49], 1) if q else "",
        "p95_ms": round(q[94], 1) if q and total >= 100 else "",
        "p99_ms": round(q[98], 1) if q and total >= 500 else "",
        "req_per_s": round(len(good) / elapsed, 1),
        "health_max_ms": round(max(health) * 1000, 1),
        "cpu_avg_pct": round(statistics.mean(cpu), 1),
        "mem_peak_mb": round(max(mem), 1),
    }
    if real:
        row["status_codes"] = " ".join(f"{k}:{v}" for k, v in sorted(collections.Counter(s for *_, s in results).items(), key=str))
    return row


def save_environment():
    os.makedirs("reports", exist_ok=True)
    with open("reports/environment.txt", "w") as f:
        f.write(f"OS: {platform.platform()}\nCPU: {platform.processor()}\n")
        f.write(f"Logical cores: {psutil.cpu_count()}\n")
        f.write(f"RAM GB: {psutil.virtual_memory().total / 1024 ** 3:.1f}\n")
        f.write(f"Python: {platform.python_version()}\n")
        for p in ["fastapi", "uvicorn", "chromadb", "groq", "sentence-transformers", "httpx"]:
            try:
                f.write(f"{p}: {version(p)}\n")
            except PackageNotFoundError:
                f.write(f"{p}: not installed\n")
        f.write(f"FAKE_LLM_DELAY (this window): {os.getenv('FAKE_LLM_DELAY')}\n")


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--pid", type=int, required=True)
    ap.add_argument("--path", default="/ask")
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    ap.add_argument("--real", action="store_true", help="small run against real Groq")
    args = ap.parse_args()

    server = psutil.Process(args.pid)
    save_environment()

    async with httpx.AsyncClient(base_url=args.url, timeout=120) as client:
        for _ in range(3 if args.real else 10):                  # warm-up, not recorded
            _, ok, status = await one_request(client, args.path, args.real)
            if not ok:
                raise SystemExit(f"Warm-up failed (status {status}). Is the server running with the right settings "
                                 "and the handbook uploaded?")

    levels, runs = (REAL_LEVELS, REAL_RUNS) if args.real else (LEVELS, RUNS)
    out = "reports/benchmark_real_groq.csv" if args.real else "reports/benchmark_results.csv"
    new_file = not os.path.exists(out)
    with open(out, "a", newline="") as f:
        writer = None
        for concurrency, total in levels:
            for run in range(1, runs + 1):
                row = {"time": datetime.now().isoformat(timespec="seconds"), "label": args.label,
                       "path": args.path, "concurrency": concurrency, "run": run}
                row.update(await run_level(args.url, args.path, concurrency, total, server, args.real))
                if writer is None:
                    writer = csv.DictWriter(f, fieldnames=list(row.keys()))
                    if new_file:
                        writer.writeheader()
                writer.writerow(row)
                f.flush()
                print(row)
                if args.real:
                    await asyncio.sleep(20)                       # let Groq's rate limit recover


asyncio.run(main())
