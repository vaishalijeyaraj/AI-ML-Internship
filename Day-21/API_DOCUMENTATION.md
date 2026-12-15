# RAG API (Day 21) - API documentation

Upload a PDF or TXT file, then ask questions about it. Answers come with their sources.
Interactive documentation: <http://127.0.0.1:8000/docs> (generated from the code, always current).

* **V1** (`/v1/...`) is the original synchronous API (the Day 17 behaviour).
* **V2** (`/v2/...`) is the asynchronous API: same RAG logic, different execution.
* `/health` and `/documents` are shared by both versions.

## 1. Run it

```
python -m uvicorn main:app --port 8000
```

Use **one** server process (no `--workers`): the job registry lives in that process's memory.
Settings (environment variables or `.env`):

| Variable | Default | Meaning |
|---|---|---|
| `GROQ_API_KEY` | - | Groq key (not needed in fake mode) |
| `RELEVANCE_THRESHOLD` | off | Cosine-distance cut-off for "not relevant" |
| `CHROMA_PATH` | `./chroma_store` | Where vectors are stored |
| `MAX_CONCURRENT_ASK` | 200 | Questions answered at the same time, per version |
| `ASK_QUEUE_TIMEOUT` | 30 | Seconds a question may wait for a free slot before `503` |
| `GROQ_MAX_RETRIES` | 5 | Groq automatic retries (0 = rate limits show as errors) |
| `REQUEST_LOG` | 1 | `0` switches off the per-request log line |
| `FAKE_LLM_DELAY` | unset | Benchmark mode: wait N seconds, answer `FAKE ANSWER`, never call Groq |

## 2. Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Liveness and number of stored chunks |
| GET | `/documents` | Finished documents (a document still being indexed is not listed) |
| DELETE | `/documents/{doc_id}` | Delete a document and its chunks |
| POST | `/v1/upload` | Upload; replies when indexing is **finished** |
| POST | `/v1/ask` | Ask a question (synchronous) |
| POST | `/v2/upload` | Upload; replies **accepted**, indexes in the background |
| GET | `/v2/jobs/{job_id}` | Status of a V2 upload |
| POST | `/v2/ask` | Ask a question (asynchronous) |

### Changes from Day 17
`/upload` is now `/v1/upload` and `/ask` is now `/v1/ask`. Their behaviour is the same. New: every response has
two headers, errors have one shape, and the codes `409` and `503` exist.

## 3. Headers and error format (all endpoints)

Every response carries `X-Request-ID` (this one HTTP request) and `X-Process-Time-ms` (time until the response
started). A **job ID** is different: it identifies a background indexing job, which can outlive the request.

Every error has this shape:

```json
{"detail": "Unknown job ID. (Job records are lost when the server restarts.)", "request_id": "83815a3fdaa6"}
```

A `422` adds a list of the invalid fields:

```json
{"detail": "Invalid request.",
 "errors": [{"field": "question", "message": "String should have at least 1 character"}],
 "request_id": "1ab9064fa69a"}
```

| Code | When |
|---|---|
| 400 | Empty file (0 bytes) |
| 404 | No documents yet, unknown `doc_id`, unknown job or document |
| 409 | The document is being indexed or deleted right now (V1 upload, delete, or asking for it by `doc_id`) |
| 413 | File over 10 MB, or PDF over 100 pages |
| 415 | Not a `.pdf`/`.txt`, or the content does not match (a text file renamed `.pdf`, binary `.txt`) |
| 422 | Invalid request fields; password-protected or corrupted PDF; no extractable text; not UTF-8 |
| 429 | Groq is rate-limiting |
| 500 | Indexing failed (nothing was kept) |
| 502 | The language-model service failed |
| 503 | Too many questions at once and none got a slot within `ASK_QUEUE_TIMEOUT` |

## 4. V1

### POST `/v1/upload`
Multipart form, field `file` (`.pdf` or `.txt`). Reply `200` when the document is fully indexed.

```json
{"message": "Uploaded and indexed.", "doc_id": "8bd160052353", "filename": "valid_policy.pdf",
 "file_type": "pdf", "chunks": 2, "duplicate": false, "pages": 2, "pages_failed": [], "pages_without_text": []}
```
The same file again returns `{"message": "Duplicate file, already indexed.", "doc_id": "...", "filename": "...", "duplicate": true}`.
The `doc_id` is the first 12 characters of the file's SHA-256, so the same bytes always get the same ID.

### POST `/v1/ask`
```json
{"question": "How many days of paid sick leave do employees get?", "doc_id": null, "top_k": 3}
```
`question`: 1-1000 characters. `doc_id` (optional): ask one document only. `top_k`: 1-10 (default 3).

```json
{"question": "How many days of paid sick leave do employees get?", "answer": "4 days.", "abstained": false,
 "threshold": null,
 "sources": [{"filename": "valid_policy.pdf", "file_type": "pdf", "chunk_index": 0, "distance": 0.165,
              "text": "Leave Policy\nEmployees receive 4 days of paid sick leave per year.", "page": 1}],
 "latency_s": 1.01}
```
`distance` is cosine distance (lower = closer). `page` appears only for PDFs. If `RELEVANCE_THRESHOLD` is set
and the closest chunk is farther than it, the reply has `"abstained": true` and no language model is called.

## 5. V2

### POST `/v2/ask`
Same request and reply as `/v1/ask`. The server stays free while Groq answers, so many more questions can be
in progress at once.

### POST `/v2/upload`
Same form as V1. **This is an intentional change in the contract:** the reply comes *before* the document is
searchable.

* Done immediately: file type, size, content, password, corruption, page count, blank text file.
  Problems return the same `400/413/415/422` errors as V1.
* Done after the reply (background): text extraction, chunking, embedding, storing.

`202 Accepted`:
```json
{"message": "Accepted. Indexing continues in the background.", "job_id": "9f03d128c0a2",
 "doc_id": "b818287ee69e", "filename": "valid_policy.pdf", "status": "processing",
 "status_url": "/v2/jobs/9f03d128c0a2", "duplicate": false}
```
* The same file while it is already being indexed returns `202` with `"duplicate": true` and the **running** job.
* A file that is already indexed returns `200` `Duplicate file, already indexed.` (as V1).
* A scanned PDF with no text layer is only discovered during extraction, so it appears as a **failed job**.

### GET `/v2/jobs/{job_id}`
```json
{"job_id": "9f03d128c0a2", "doc_id": "b818287ee69e", "filename": "valid_policy.pdf", "status": "completed",
 "api_version": "v2", "created_at": "2026-12-15T12:37:15+00:00", "finished_at": "2026-12-15T12:37:15+00:00",
 "duration_s": 0.02, "chunks": 2, "pages": 2, "pages_failed": [], "pages_without_text": [], "error": null}
```
`status` is `processing`, `completed` or `failed` (then `error` says why and nothing from the upload is kept).

#### Job lifecycle
```
upload ─ quick checks ─► processing ─► completed   (document now searchable)
              │                 └────► failed      (error message; partial chunks removed)
              └─► rejected at once (400 / 413 / 415 / 422)
```

## 6. Rules that protect your data
* A document being indexed (by V1 or V2) is **hidden** from `/documents`, `/v1/ask` and `/v2/ask`.
  Asking for it by `doc_id` returns `409`.
* It cannot be deleted while it is being indexed (`409`), and a second upload of it cannot start.
* If indexing fails, everything stored by that upload is removed.
* At server start, any half-indexed document left by a crash or restart is removed.

## 7. Known limits
* **Job records live in memory** and are lost when the server restarts (a document that finished is not affected).
* **One server process only**: with several workers each would have its own registry.
* A running background job cannot be cancelled and has no timeout, so a very large upload keeps its thread busy.
* A timeout on a V2 request does not stop a worker thread that is already running embedding or search.
* No user accounts: all documents share one collection; `doc_id` filtering is not security.
* If the server crashes with an unhandled error, that `500` reply has no `X-Request-ID` header (it is still logged).
