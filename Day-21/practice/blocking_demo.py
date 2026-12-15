import asyncio, time
from fastapi import FastAPI

app = FastAPI()

@app.get("/sync")
def sync_wait():              # runs in a worker thread
    time.sleep(2)
    return {"ok": True}

@app.get("/wrong")
async def wrong_wait():       # blocks the event loop
    time.sleep(2)
    return {"ok": True}

@app.get("/async")
async def async_wait():       # frees the event loop while waiting
    await asyncio.sleep(2)
    return {"ok": True}