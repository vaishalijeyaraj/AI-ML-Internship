"""
Tests for the Day 21 additions: /v2/ask, /v2/upload (background jobs), job tracking, middleware,
one error format, concurrency limits, and clean-up after a crash.

These tests use a fake LLM (see the fast_fake_llm fixture), so they need no Groq key. The ones marked
`live` call the real Groq API and are skipped without a key.

Run all:  pytest -v        Offline only:  pytest -v -m "not live"
"""
import time
from concurrent.futures import ThreadPoolExecutor

import pytest

import rag_core
from conftest import make_client, upload
from dependencies import get_llm

QUESTION = {"question": "How many days of paid sick leave do employees get?"}


# ======================= V2 upload = background job =======================
def test_v2_upload_is_accepted_then_job_completes(client, files):
    r = upload(client, files("valid_policy.pdf"), "v2")
    assert r.status_code == 202
    body = r.json()
    assert body["status"] == "processing" and body["duplicate"] is False
    assert body["status_url"] == f"/v2/jobs/{body['job_id']}"

    job = client.get(body["status_url"]).json()     # the test client waits for background work to finish
    assert job["status"] == "completed" and job["chunks"] >= 2 and job["pages"] == 2
    assert job["api_version"] == "v2" and job["duration_s"] is not None and job["error"] is None
    assert client.get("/documents").json()["count"] == 1


def test_job_id_and_request_id_are_different(client, files):
    r = upload(client, files("valid_policy.pdf"), "v2")
    assert r.headers["X-Request-ID"] != r.json()["job_id"]


def test_v2_duplicate_after_completion(client, files):
    upload(client, files("valid_policy.pdf"), "v2")
    again = upload(client, files("valid_policy.pdf"), "v2")
    assert again.status_code == 200 and again.json()["duplicate"] is True
    assert client.get("/documents").json()["count"] == 1


def test_unknown_job(client):
    r = client.get("/v2/jobs/doesnotexist")
    assert r.status_code == 404 and "request_id" in r.json()


@pytest.mark.parametrize("name,status", [
    ("empty.pdf", 400), ("empty.txt", 400), ("notes.docx", 415), ("photo.png", 415), ("fake.pdf", 415),
    ("binary.txt", 415), ("bad_encoding.txt", 422), ("corrupted.pdf", 422), ("locked.pdf", 422),
    ("blank.txt", 422), ("oversize_11MB.pdf", 413), ("too_many_pages_101.pdf", 413),
])
def test_v2_rejects_bad_files_immediately(client, files, name, status):
    r = upload(client, files(name), "v2")
    assert r.status_code == status, r.text
    assert client.get("/health").json()["indexed_chunks"] == 0


def test_v2_scanned_pdf_is_a_failed_job(client, files):
    """No text layer is only discovered while extracting, which happens in the background."""
    r = upload(client, files("scanned.pdf"), "v2")
    assert r.status_code == 202
    job = client.get(r.json()["status_url"]).json()
    assert job["status"] == "failed" and "No extractable text" in job["error"]
    assert client.get("/health").json()["indexed_chunks"] == 0


def test_failed_job_leaves_nothing_behind_and_can_be_retried(client, files, monkeypatch):
    monkeypatch.setattr(rag_core, "EMBED_BATCH", 2)
    col = client.app.state.col
    real_add, calls = col.add, {"n": 0}

    def flaky_add(**kwargs):
        calls["n"] += 1
        if calls["n"] == 2:
            raise RuntimeError("simulated database failure")
        return real_add(**kwargs)

    monkeypatch.setattr(col, "add", flaky_add)
    r = upload(client, files("large_50_pages.pdf"), "v2")
    job = client.get(r.json()["status_url"]).json()
    assert job["status"] == "failed" and "Nothing from this upload was kept" in job["error"]
    assert col.count() == 0 and client.get("/documents").json()["count"] == 0

    monkeypatch.setattr(col, "add", real_add)         # the fault is gone: the same file now works
    retry = upload(client, files("large_50_pages.pdf"), "v2")
    assert client.get(retry.json()["status_url"]).json()["status"] == "completed"


# ======================= protection while a document is being indexed =======================
def test_unfinished_documents_are_hidden_and_protected(client, files, fast_fake_llm):
    path = files("valid_policy.pdf")
    doc_id = upload(client, path).json()["doc_id"]
    jobs = client.app.state.jobs
    job, created = jobs.claim(doc_id, "valid_policy.pdf", "v2")     # pretend it is being (re)indexed right now
    assert created

    assert client.get("/documents").json()["count"] == 0                                  # not listed
    assert client.post("/v1/ask", json=QUESTION).status_code == 404                        # not searchable
    assert client.post("/v2/ask", json=QUESTION).status_code == 404
    assert client.post("/v2/ask", json={**QUESTION, "doc_id": doc_id}).status_code == 409  # asked for it by id
    assert client.delete(f"/documents/{doc_id}").status_code == 409                        # cannot delete
    assert upload(client, path, "v1").status_code == 409                                   # no second indexing
    again = upload(client, path, "v2")                                                     # V2 hands back the running job
    assert again.status_code == 202 and again.json()["duplicate"] is True and again.json()["job_id"] == job["job_id"]

    jobs.finish(job["job_id"])
    assert client.get("/documents").json()["count"] == 1
    assert client.post("/v2/ask", json=QUESTION).status_code == 200
    assert client.delete(f"/documents/{doc_id}").status_code == 200


def test_startup_removes_half_indexed_documents(tmp_path, monkeypatch):
    path = str(tmp_path / "chroma")
    col = rag_core.open_collection(path)
    meta = {"doc_id": "half", "filename": "x.txt", "file_type": "txt", "chunk_index": 0,
            "file_hash": "h", "uploaded_at": "now", "chunk_total": 3}           # claims 3 chunks, only 1 exists
    col.add(ids=["half-0"], documents=["a"], embeddings=rag_core.embed(["a"]), metadatas=[meta])
    del col
    with make_client(tmp_path, monkeypatch) as c:
        assert c.get("/health").json()["indexed_chunks"] == 0


# ======================= V1 and V2 must do the same thing =======================
def test_v1_and_v2_give_the_same_answer_and_sources(client, files, fast_fake_llm):
    upload(client, files("valid_policy.pdf"))
    a = client.post("/v1/ask", json=QUESTION).json()
    b = client.post("/v2/ask", json=QUESTION).json()
    assert a["sources"] == b["sources"] and a["answer"] == b["answer"] == "FAKE ANSWER"
    assert set(a) == set(b) == {"question", "answer", "abstained", "threshold", "sources", "latency_s"}


def test_v1_and_v2_index_identically(tmp_path, monkeypatch, files):
    seen = {}
    for version in ("v1", "v2"):
        with make_client(tmp_path, monkeypatch, name=version) as c:
            r = upload(c, files("large_50_pages.pdf"), version)
            assert r.status_code in (200, 202)
            data = c.app.state.col.get(include=["documents", "metadatas"])
            seen[version] = (sorted(data["documents"]),
                             sorted((m["page"], m["chunk_index"], m["chunk_total"]) for m in data["metadatas"]))
    assert seen["v1"] == seen["v2"]


@pytest.mark.parametrize("version", ["v1", "v2"])
def test_ask_validation_and_error_shape(client, files, fast_fake_llm, version):
    upload(client, files("valid_policy.pdf"))
    r = client.post(f"/{version}/ask", json={"question": "a" * 1001})
    assert r.status_code == 422
    body = r.json()
    assert body["detail"] == "Invalid request." and body["errors"][0]["field"] == "question"
    assert body["request_id"] == r.headers["X-Request-ID"]
    assert client.post(f"/{version}/ask", json={"question": "   "}).status_code == 422
    assert client.post(f"/{version}/ask", json={}).status_code == 422
    missing = client.post(f"/{version}/ask", json={**QUESTION, "doc_id": "nope"})
    assert missing.status_code == 404 and missing.json()["request_id"] == missing.headers["X-Request-ID"]


def test_no_documents_yet(client, fast_fake_llm):
    assert client.post("/v1/ask", json=QUESTION).status_code == 404
    assert client.post("/v2/ask", json=QUESTION).status_code == 404


@pytest.mark.parametrize("version", ["v1", "v2"])
def test_llm_failure_becomes_a_controlled_error(client, files, version):
    class Failing:
        def ask(self, q, docs):
            raise rag_core.LLMError(429, "rate limited")

        async def ask_async(self, q, docs):
            raise rag_core.LLMError(429, "rate limited")

    upload(client, files("valid_policy.pdf"))
    client.app.dependency_overrides[get_llm] = lambda: Failing()
    try:
        r = client.post(f"/{version}/ask", json=QUESTION)
    finally:
        client.app.dependency_overrides.clear()
    assert r.status_code == 429 and r.json()["detail"] == "rate limited"


# ======================= middleware =======================
def test_every_response_has_request_id_and_timing(client):
    a, b = client.get("/health"), client.get("/health")
    assert a.headers["X-Request-ID"] != b.headers["X-Request-ID"] and len(a.headers["X-Request-ID"]) == 12
    assert float(a.headers["X-Process-Time-ms"]) >= 0
    assert client.get("/nope").headers["X-Request-ID"]                      # also on errors


# ======================= concurrency =======================
def _burst(client, path, n):
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=n) as pool:
        replies = list(pool.map(lambda _: client.post(path, json=QUESTION), range(n)))
    return replies, time.perf_counter() - started


@pytest.mark.parametrize("version", ["v1", "v2"])
def test_twenty_questions_at_once_overlap(tmp_path, files, monkeypatch, version):
    """20 requests that each wait 0.4 s must take about 0.4 s in total, not 8 s."""
    monkeypatch.setenv("FAKE_LLM_DELAY", "0.4")
    with make_client(tmp_path, monkeypatch) as c:
        upload(c, files("valid_policy.pdf"))
        replies, seconds = _burst(c, f"/{version}/ask", 20)
    assert all(r.status_code == 200 and r.json()["answer"] == "FAKE ANSWER" for r in replies)
    assert seconds < 3.0, f"took {seconds:.1f}s: requests were not overlapping"


@pytest.mark.parametrize("version", ["v1", "v2"])
def test_busy_server_says_503_instead_of_hanging(tmp_path, files, monkeypatch, version):
    monkeypatch.setenv("FAKE_LLM_DELAY", "1.0")
    monkeypatch.setenv("MAX_CONCURRENT_ASK", "1")
    monkeypatch.setenv("ASK_QUEUE_TIMEOUT", "0.2")
    with make_client(tmp_path, monkeypatch) as c:
        upload(c, files("valid_policy.pdf"))
        replies, _ = _burst(c, f"/{version}/ask", 2)
    assert sorted(r.status_code for r in replies) == [200, 503]


def test_health_stays_quick_while_v2_questions_wait(tmp_path, files, monkeypatch):
    monkeypatch.setenv("FAKE_LLM_DELAY", "1.0")
    with make_client(tmp_path, monkeypatch) as c:
        upload(c, files("valid_policy.pdf"))
        pool = ThreadPoolExecutor(max_workers=60)
        waiting = [pool.submit(c.post, "/v2/ask", json=QUESTION) for _ in range(60)]
        time.sleep(0.3)
        t0 = time.perf_counter()
        assert c.get("/health").status_code == 200
        quick = time.perf_counter() - t0
        assert all(f.result().status_code == 200 for f in waiting)
        pool.shutdown()
    assert quick < 0.5


# ======================= live (real Groq) =======================
@pytest.mark.live
def test_v2_live_answer_and_source(client, files):
    upload(client, files("valid_policy.pdf"))
    r = client.post("/v2/ask", json={**QUESTION})
    assert r.status_code == 200
    assert "4" in r.json()["answer"] and r.json()["sources"][0]["page"] == 1


@pytest.mark.live
def test_v2_live_wrong_key_is_a_controlled_error(client, files, monkeypatch):
    upload(client, files("valid_policy.pdf"))
    monkeypatch.setenv("GROQ_API_KEY", "gsk_this_key_is_wrong")
    rag_core.reset_llm_client()
    try:
        r = client.post("/v2/ask", json=QUESTION)
        assert r.status_code == 502
        assert "Traceback" not in r.text and "gsk_" not in r.text
    finally:
        rag_core.reset_llm_client()
