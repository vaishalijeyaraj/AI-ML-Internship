import asyncio, time, httpx

async def run(path, n):
    limits = httpx.Limits(max_connections=n)
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8001", timeout=120, limits=limits) as c:
        t0 = time.perf_counter()
        await asyncio.gather(*(c.get(path) for _ in range(n)))
        print(f"{path:7} {n:3} requests: {time.perf_counter() - t0:.1f} s")

async def main():
    for path, n in [("/sync", 10), ("/wrong", 10), ("/async", 10), ("/sync", 100), ("/async", 100)]:
        await run(path, n)

asyncio.run(main())