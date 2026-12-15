"""
middleware.py  -  code that wraps EVERY request (V1, V2, health, errors).

For each request it:
  1. creates a request ID (identifies this one HTTP request; a background JOB has its own job ID),
  2. starts a monotonic timer (time.perf_counter: never jumps if the clock is adjusted),
  3. adds X-Request-ID and X-Process-Time-ms headers to the response,
  4. logs method, path, status and time, also for failures.

It is written as plain ASGI middleware (not BaseHTTPMiddleware) so it adds very little overhead and
does not interfere with background tasks. The time covers everything up to the moment the response
starts; a background job's own time is recorded in its job record.
Limit: if the server crashes with an unhandled error, the 500 reply is built outside this
middleware and has no X-Request-ID header (it is still logged).
"""
import logging
import os
import time
import uuid

from starlette.datastructures import MutableHeaders

logger = logging.getLogger("rag.requests")


class RequestContextMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request_id = uuid.uuid4().hex[:12]
        scope.setdefault("state", {})["request_id"] = request_id
        started = time.perf_counter()
        outcome = {"status": 500}

        async def send_with_headers(message):
            if message["type"] == "http.response.start":
                outcome["status"] = message["status"]
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = request_id
                headers["X-Process-Time-ms"] = f"{(time.perf_counter() - started) * 1000:.1f}"
            await send(message)

        try:
            await self.app(scope, receive, send_with_headers)
        finally:
            if os.getenv("REQUEST_LOG", "1") != "0":
                logger.info("%s %s -> %s in %.1f ms [request %s]", scope["method"], scope["path"],
                            outcome["status"], (time.perf_counter() - started) * 1000, request_id)
