"""
jobs.py  -  a small in-memory registry of document-indexing jobs.

Why it exists: V2 uploads reply "accepted" and index in the background, so something must remember
(a) which documents are being indexed right now and (b) how each job ended.
Both /v1/upload and /v2/upload register here, so the two can never work on the same document at once.

Limits, on purpose (documented in the report):
  * It lives in memory: job records are lost when the server restarts.
  * It is shared by all requests of ONE server process, so run a single worker.
"""
import threading
import time
import uuid
from datetime import datetime, timezone

PROCESSING, COMPLETED, FAILED = "processing", "completed", "failed"
MAX_FINISHED_JOBS = 500            # keep memory small: drop the oldest finished records


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class JobRegistry:
    def __init__(self):
        self._lock = threading.Lock()   # V1 uploads run in threads, V2 on the event loop: both touch this
        self._jobs = {}                 # job_id -> record
        self._active = {}               # doc_id -> job_id (only jobs still processing)
        self._started = {}              # job_id -> perf_counter() at creation

    def claim(self, doc_id, filename, api_version):
        """Try to start a job for this document. Returns (record, created).
        created=False means a job for the same document is already running: use that record instead."""
        with self._lock:
            running = self._active.get(doc_id)
            if running:
                return dict(self._jobs[running]), False
            job_id = uuid.uuid4().hex[:12]          # a JOB id: different from the per-request id
            record = {"job_id": job_id, "doc_id": doc_id, "filename": filename, "status": PROCESSING,
                      "api_version": api_version, "created_at": _now(), "finished_at": None,
                      "duration_s": None, "chunks": None, "pages": None, "pages_failed": None,
                      "pages_without_text": None, "error": None}
            self._jobs[job_id] = record
            self._active[doc_id] = job_id
            self._started[job_id] = time.perf_counter()
            return dict(record), True

    def _close(self, job_id, status, **fields):
        with self._lock:
            record = self._jobs.get(job_id)
            if record is None:
                return
            record.update(fields)
            record["status"] = status
            record["finished_at"] = _now()
            record["duration_s"] = round(time.perf_counter() - self._started.pop(job_id, time.perf_counter()), 2)
            if self._active.get(record["doc_id"]) == job_id:
                del self._active[record["doc_id"]]
            finished = [j for j, r in self._jobs.items() if r["status"] != PROCESSING]
            for old in finished[:max(0, len(finished) - MAX_FINISHED_JOBS)]:
                del self._jobs[old]

    def finish(self, job_id, **fields):
        self._close(job_id, COMPLETED, **fields)

    def fail(self, job_id, error):
        self._close(job_id, FAILED, error=str(error))

    def get(self, job_id):
        with self._lock:
            record = self._jobs.get(job_id)
            return dict(record) if record else None

    def is_active(self, doc_id):
        with self._lock:
            return doc_id in self._active

    def active_doc_ids(self):
        with self._lock:
            return set(self._active)
