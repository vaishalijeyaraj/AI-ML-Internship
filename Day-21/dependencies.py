"""
dependencies.py  -  the things endpoints receive through FastAPI's Depends().

Two kinds of dependency:
  * app-wide, created once in main.py's lifespan (database collection, job registry, limiter):
    these are read from app.state;
  * built per call from settings (the LLM service, the settings object).
Tests can swap any of them with app.dependency_overrides (for example a fake LLM).
"""
import asyncio
import os
import threading
import time
from contextlib import asynccontextmanager, contextmanager
from dataclasses import dataclass

from fastapi import HTTPException, Request

import rag_core


# ---------------- settings ----------------
@dataclass
class Settings:
    relevance_threshold: float | None
    max_concurrent_ask: int      # same limit for /v1/ask and /v2/ask
    queue_timeout_s: float       # how long a request may wait for a free slot before "503 busy"
    fake_llm_delay: float | None  # benchmark mode: wait this long instead of calling Groq

    @classmethod
    def from_env(cls):
        fake = os.getenv("FAKE_LLM_DELAY", "").strip()
        return cls(
            relevance_threshold=rag_core.get_threshold(),
            max_concurrent_ask=int(os.getenv("MAX_CONCURRENT_ASK", "200")),
            queue_timeout_s=float(os.getenv("ASK_QUEUE_TIMEOUT", "30")),
            fake_llm_delay=float(fake) if fake else None,
        )


def get_settings():
    return Settings.from_env()


# ---------------- concurrency limit ----------------
class AskLimiter:
    """Caps how many questions are being answered at once, so a burst cannot overload Groq or the CPU.
    A request that waits too long for a slot gets a clear 503 instead of hanging.
    V1 (threads) and V2 (event loop) use their own counter of the SAME size."""

    def __init__(self, max_concurrent, queue_timeout):
        self.queue_timeout = queue_timeout
        self._sync = threading.BoundedSemaphore(max_concurrent)
        self._async = asyncio.Semaphore(max_concurrent)

    @contextmanager
    def sync_slot(self):
        if not self._sync.acquire(timeout=self.queue_timeout):
            raise HTTPException(503, "The server is busy. Please try again shortly.")
        try:
            yield
        finally:
            self._sync.release()

    @asynccontextmanager
    async def async_slot(self):
        try:
            await asyncio.wait_for(self._async.acquire(), timeout=self.queue_timeout)
        except asyncio.TimeoutError:
            raise HTTPException(503, "The server is busy. Please try again shortly.")
        try:
            yield
        finally:
            self._async.release()


# ---------------- LLM service (real Groq or a fake with a fixed delay) ----------------
class GroqService:
    def ask(self, question, docs):
        return rag_core.ask_llm(question, docs)

    async def ask_async(self, question, docs):
        return await rag_core.ask_llm_async(question, docs)


class FakeService:
    """Stands in for Groq in benchmarks and tests: waits `delay` seconds, then returns a fixed answer.
    The sync version blocks the thread (like the sync Groq client); the async version awaits (like AsyncGroq)."""

    def __init__(self, delay):
        self.delay = delay

    def ask(self, question, docs):
        time.sleep(self.delay)
        return "FAKE ANSWER"

    async def ask_async(self, question, docs):
        await asyncio.sleep(self.delay)
        return "FAKE ANSWER"


_groq_service = GroqService()


def get_llm():
    delay = Settings.from_env().fake_llm_delay
    return FakeService(delay) if delay is not None else _groq_service


# ---------------- app-wide resources (made in main.py's lifespan) ----------------
def get_col(request: Request):
    return request.app.state.col


def get_jobs(request: Request):
    return request.app.state.jobs


def get_limiter(request: Request):
    return request.app.state.limiter
