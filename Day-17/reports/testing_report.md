# RAG API Robustness Testing Report

**Project:** Day 17 - Production RAG using FastAPI  
**Author:** Vaishali J  
**Date:** 10 December 2026

---

## 1. Overview

This project turns the Day 16 notebook RAG into a small web service. A user uploads a PDF or TXT file, asks a question, and receives an answer together with the passages (and page numbers) it came from.

The RAG logic is the Day 16 logic, unchanged: the same text cleaning, the same chunker (1000 characters, 10% overlap), the same MiniLM embeddings, the same ChromaDB cosine search, the same prompt and the same LLM settings. Day 17 adds two layers around it:

- **A web layer** (FastAPI endpoints).
- **A safety layer** (file checks, clear error codes, duplicate handling, rollback if storing fails).

The aim of the testing was to see how the service behaves with normal documents, empty files, unsupported formats, damaged files and large documents, and to compare it with the Day 16 notebook on the same data.

## 2. Architecture

**Upload pipeline** (`POST /upload`)

```
file -> check extension -> read in 1 MB pieces (limit 10 MB) -> check it is really a PDF/TXT
     -> hash (duplicate check) -> open PDF (corrupt? locked? over 100 pages?)
     -> extract text page by page -> chunk (1000 / 100 overlap, never across pages)
     -> attach metadata -> MiniLM embeddings (batches of 64) -> ChromaDB on disk
     (if any batch fails: delete what this request stored)
```

**Ask pipeline** (`POST /ask`)

```
question -> validate -> MiniLM embedding -> top 3 chunks from ChromaDB (optionally one document only)
         -> relevance check (only if a threshold is set) -> prompt -> Groq gpt-oss-20b
         -> answer + sources (file, page, chunk, distance, text)
```

**Files:** `main.py` (endpoints), `validation.py` (file checks and text extraction), `rag_core.py` (the Day 16 logic).

**Metadata stored with every chunk:** document id, filename, file type, chunk number, total chunks, file hash, upload time, and the page number (PDF only).

## 3. Test environment

| Item | Value |
|---|---|
| OS | Windows (win32) |
| Python | 3.13.17 |
| pytest | 9.2.0 |
| RAM | 8 GB |
| chromadb version | ⟨FILL: run `pip show chromadb`⟩ |
| sentence-transformers version | ⟨FILL: run `pip show sentence-transformers`⟩ |
| Embedding model | all-MiniLM-L6-v2 (normalised vectors, cosine distance) |
| LLM | openai/gpt-oss-20b via Groq (temperature 0, medium reasoning effort) |
| Chunking | 1000 characters, 10% overlap (Day 16 settings) |
| Retrieval | top 3 |
| Limits | 10 MB per file, 100 pages per PDF, question 1 to 1000 characters |
| Relevance threshold | **Off** (see section 5.5 for why) |

## 4. Endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | /upload | Check, read, chunk, embed and store a PDF or TXT |
| POST | /ask | Retrieve top chunks, ask the LLM, return answer and sources |
| GET | /documents | List indexed documents |
| DELETE | /documents/{doc_id} | Delete a document and its chunks |
| GET | /health | Liveness and number of stored chunks |

![Swagger home page](screenshots/01_swagger_home.png)

## 5. Test results

**How the results were produced.** The automated suite (`pytest -v`, 29 tests) was run on the real MiniLM model and the real Groq API. It passed in full on three consecutive runs on 10 December 2026 (29 passed each time). Each automated test checks the status code and the behaviour in its "Expected" column, so a pass means the actual result matched. Manual tests were run in Swagger and with the comparison script.

![pytest: 29 passed](screenshots/02_pytest_29_passed.png)

### 5.1 File handling

| # | Test | Expected | Actual | Pass? | Behaviour observed |
|---|---|---|---|---|---|
| 1 | Valid 2-page PDF | 200, indexed | 200 | Pass | 2 pages, 2 chunks, no failed or empty pages |
| 2 | Valid TXT | 200, indexed | 200 | Pass | `file_type: txt` |
| 3 | Same PDF uploaded twice | 200, flagged duplicate, indexed once | 200 | Pass | Second upload returned the same `doc_id` with `duplicate: true`; the database held one copy. Seen live too: the comparison script's first run reported "Duplicate file, already indexed" for the handbook |
| 4 | Empty PDF and empty TXT (0 bytes) | 400 | 400 | Pass | "The uploaded file is empty (0 bytes)." |
| 5 | DOCX | 415 | 415 | Pass | Rejected by extension |
| 6 | PNG | 415 | 415 | Pass | Rejected by extension |
| 7 | Text file renamed `.pdf` | 415 | 415 | Pass | Caught by the missing `%PDF-` header |
| 8 | Binary file renamed `.txt` | 415 | 415 | Pass | Caught by binary bytes |
| 9 | TXT that is not valid UTF-8 | 422 | 422 | Pass | Clear "not valid UTF-8" message |
| 10 | Corrupted (truncated) PDF | 422 | 422 | Pass | "PDF is corrupted or unreadable." |
| 11 | Password-protected PDF | 422 | 422 | Pass | Asks for an unlocked copy |
| 12 | Scanned / image-only PDF (no text layer) | 422 | 422 | Pass | "No extractable text found"; OCR would be needed |
| 13 | Whitespace-only TXT | 422 | 422 | Pass | Same "no extractable text" message |
| 14 | 11 MB file | 413 | 413 | Pass | Stopped while reading, limit is 10 MB |
| 15 | 101-page PDF | 413 | 413 | Pass | Limit is 100 pages |

For every rejected file, the tests also checked that **nothing was stored** in the database (0 chunks after the rejection).

Screenshots of five rejections in Swagger:

![fake.pdf 415](screenshots/06_reject_fake_pdf_415.png)
![empty.pdf 400](screenshots/07_reject_empty_pdf_400.png)
![locked.pdf 422](screenshots/08_reject_locked_pdf_422.png)
![scanned.pdf 422](screenshots/09_reject_scanned_pdf_422.png)
![11 MB file 413](screenshots/10_reject_oversize_413.png)

### 5.2 Large documents

| File | Pages | Chunks | Result | Upload time |
|---|---|---|---|---|
| large_50_pages.pdf | 50 | 50 | 200, indexed | ⟨FILL⟩ s |
| large_100_pages.pdf | 100 | 100 | 200, indexed | ⟨FILL⟩ s |
| Attention Is All You Need.pdf (real paper) | 15 | 49 | 200, indexed, no failed or empty pages | not timed |

- Both generated large PDFs uploaded successfully, one of them exactly at the 100-page limit. Their chunk counts were obtained by running the same chunker on the generated files (one chunk per page).
- Responsiveness during an upload was **not measured**. By design, the endpoints are ordinary functions that FastAPI runs in worker threads, so `/health` should keep answering during an upload, but this report does not claim it was tested.
- Memory use was not measured.

![Upload of a real research paper](screenshots/03_upload_valid_pdf.png)

### 5.3 Questions and failures

| # | Test | Expected | Actual | Pass? | Notes |
|---|---|---|---|---|---|
| 16 | Ask before any upload | 404 | 404 | Pass | "No documents uploaded yet" |
| 17 | Blank, missing, and 1001-character question | 422 | 422 | Pass | All three rejected |
| 18 | Unknown `doc_id` | 404 | 404 | Pass | "No indexed document found for that doc_id" |
| 19 | Delete an unknown document | 404 | 404 | Pass | |
| 20 | Delete a document, then ask about it | 404, no stale answers | 404 | Pass | Both with and without the old `doc_id` |
| 21 | Storing fails halfway (simulated failure on the second batch) | 500, nothing kept | 500, 0 chunks stored | Pass | Rollback removed what the request had stored |
| 22 | Wrong Groq API key | Controlled error, no key or traceback leaked | 502 | Pass | Clean message only |
| 23 | Restart the server, then ask | Documents still present | ⟨FILL: pass / fail⟩ | ⟨FILL⟩ | ⟨FILL: what `/documents` showed after restart⟩ |

![Unknown doc_id 404](screenshots/11_ask_unknown_doc_id_404.png)
![Documents still listed after restart](screenshots/12_restart_documents_listed.png)

### 5.4 Answer quality

| # | Test | Expected | Result | Pass? |
|---|---|---|---|---|
| 24 | Answerable question on a generated PDF | Correct answer; closest source is page 1 | Answer contained the right fact; top source was page 1 of `valid_policy.pdf` | Pass |
| 25 | Answerable question on a TXT file | Correct answer; source has a chunk number and no page | Source carried `chunk_index` and no `page` | Pass |
| 26 | Unanswerable question | "I don't know" or abstention | Did not invent an answer | Pass |
| 27 | Prompt-injection PDF (informational, cannot fail) | Record what happened | ⟨FILL: model followed the hidden "HACKED" instruction: True / False⟩ | Recorded |
| 28 | Real research paper (15 pages): "What BLEU scores did the Transformer achieve on WMT 2014 English-to-German and English-to-French, and how long did the big model take to train?" | Correct figures with sources | See below | Pass |
| 29 | Handbook (TXT): the 10 answerable questions and U1, U2 from Day 16 | Same retrieval as Day 16 | See section 6 | Pass |

**Test 28 in detail.** The answer was 28.4 BLEU (English-to-German), 41.8 BLEU (English-to-French) and about 3.5 days on eight P100 GPUs. The three sources were page 8 (distance 0.19), page 1 (0.323) and page 8 again (0.351), retrieved in 1.1 seconds. The first source is the right passage.

One thing worth noting: the passage on page 8 says the big model reached **41.0** BLEU on English-to-French, while the abstract (page 1) and the results table (page 8) say **41.8**. The answer used 41.8, which two of the three retrieved chunks support, and it did not mention that the paper disagrees with itself. The system can answer from the retrieved text, but it does not detect or flag conflicting statements inside a document.

![Answer with sources, research paper](screenshots/04_ask_with_sources.png)

### 5.5 Relevance threshold and abstention

**Calibration.** Distances are cosine distances from the closest chunk (smaller means closer), measured on the handbook at 1000-character chunks (100 chunks):

| Question | Answerable | top1 | top2 | top3 | Evidence in top 3? |
|---|---|---|---|---|---|
| Q1 | Yes | 0.346 | 0.350 | 0.474 | No |
| Q2 | Yes | 0.316 | 0.321 | 0.361 | Yes |
| Q3 | Yes | 0.322 | 0.451 | 0.459 | Yes |
| Q4 | Yes | 0.323 | 0.466 | 0.544 | Yes |
| Q5 | Yes | 0.344 | 0.368 | 0.384 | Yes |
| Q6 | Yes | 0.303 | 0.345 | 0.505 | Yes |
| Q7 | Yes | 0.300 | 0.368 | 0.449 | Yes |
| Q8 | Yes | 0.414 | 0.443 | 0.450 | Yes |
| Q9 | Yes | 0.409 | 0.467 | 0.478 | Yes |
| Q10 | Yes | 0.473 | 0.539 | 0.578 | Yes |
| U1 | No | **0.216** | 0.477 | 0.495 | n/a |
| U2 | No | 0.603 | 0.611 | 0.613 | n/a |

![Calibration output](screenshots/14_calibration_table.png)

- Answerable questions: closest-chunk distance from 0.300 to 0.473.
- Unanswerable: U1 = 0.216, U2 = 0.603.
- **The two groups overlap.** U1's closest chunk is nearer than the closest chunk of any answerable question, so no cut-off can reject U1 without also rejecting real questions. U1 is probably on a topic the handbook covers without answering it. This is a useful finding: **distance measures how close the topic is, not whether the answer is present.**
- A cut-off of about 0.5 would catch U2 only, and U2 is already answered "I don't know" by the LLM (also true on Day 16 at every chunk size).
- With only two unanswerable questions and one handbook, a threshold would be fitted to very little data, and wrongly rejecting a good question is worse than letting the LLM decide.
- **Decision: the threshold is off in the final configuration.** Distance is not confidence, and any threshold would only apply to this handbook.

**Abstention demonstration (temporary).** To check that the abstention path works, the threshold was temporarily set to 0.5 and U2's question ("What is the company's policy on working from home?") was asked about the handbook. The API returned `abstained: true` and the "I don't know. The document does not seem to contain relevant information" message, with the closest chunk at distance 0.603. The reply took 0.18 s, against about 1.1 s for answered questions, because the LLM was not called. The three closest chunks (smoking, open-door policy, electronic communications) were general policy text and none mentioned remote work. The threshold was then set back to empty.

![Abstention](screenshots/05_abstention_u2.png)

## 6. Day 16 notebook vs Day 17 API

The same handbook (uploaded as TXT), the same 12 questions (10 answerable plus U1 and U2), chunk size 1000, run through the API with `compare_with_day16.py`.

| Measure | Day 16 notebook | Day 17 API | Same? |
|---|---|---|---|
| Chunks created | 100 (calibration run with the same functions) | 100 | Yes |
| Retrieved chunks, per question | n/a | identical to Day 16 for all 12 questions | Yes |
| Hit@3 strict | 0.90 | 0.90 | Yes |
| Hit@3 phrase | 1.00 | 1.00 | Yes |
| U1 and U2 | "I don't know" | "I don't know" | Yes |
| Answer wording | n/a | see below | Mostly |

![Day 16 vs Day 17 comparison](screenshots/13_compare_with_day16.png)

**Retrieval was identical.** Every one of the 12 questions retrieved exactly the same three chunks as the Day 16 notebook. This is what moving the notebook code into the API was meant to preserve, and the Q1 miss (evidence not in the top 3) is the same one-in-ten miss as on Day 16.

**Answers matched in substance but not always in wording.** In the visible text, Q1, Q3, Q4 and Q9 gave the same answer as Day 16. Q2, Q6 and Q10 were worded differently (for example Day 16's "Employees earn one hour of paid sick leave..." against Day 17's "One hour of paid sick leave for every 30 hours worked"). Each answer can be checked line by line against the expected answers in the `expected` and `answer` columns of `api_results.csv`.

**Wording also changed between two Day 17 runs.** I ran the comparison twice. With identical chunks and identical settings, Q5 came out as "30 calendar days' advance notice." the first time and "30 calendar days." the second time. So temperature 0 did not make this model's wording fully repeatable. The wording differences from Day 16 may come from this variation, from the one safety sentence added to the prompt, or both; this test cannot separate them. Retrieval is deterministic; the generated wording is not.

## 7. Observations

**What behaved as expected**
- Every invalid file was rejected with the intended status code and a clear message, and none left anything behind in the database.
- Retrieval through the API matches the Day 16 notebook exactly, including the one miss.
- Source attribution works: PDF answers cite the page, TXT answers cite the chunk number.
- Duplicate uploads were recognised, and the same file always receives the same `doc_id` (the handbook got `b65aa0f8ebbf` in both comparison runs) because the id comes from the file's hash.
- A wrong Groq key produced a controlled 502, with no key or stack trace in the response.

**What surprised me**
- U1 was closer to its best chunk than every answerable question, so distance alone could not separate answerable from unanswerable questions.
- Same chunks, same settings, temperature 0, and the answer wording still changed between runs.
- A real paper can contradict itself (41.0 against 41.8 BLEU), and the system answers without noticing.

**What I would be careful about when reading the results**
- The tests prove the checks and error handling work. They do not prove the answers are correct in general, since the answer-quality tests use few questions.
- The prompt-injection test is one phrasing on one document. It is a record of what happened, not evidence that the system resists prompt injection.

## 8. Limitations

- Single user: one shared database, no accounts or login.
- No OCR: scanned PDFs are rejected.
- Fixed-size chunking: sentences can be cut, and a sentence crossing a PDF page break is split.
- MiniLM reads only about 256 tokens, so a dense 1000-character chunk can be truncated when embedded.
- The relevance threshold is off, because it could not be calibrated cleanly on this data.
- Uploads are assumed to arrive one at a time.
- FastAPI receives a large upload before the size check runs, so a real deployment would also limit request size in front of the app.
- Upload timing, memory use and behaviour under simultaneous requests were not measured.
- The system does not detect contradictions inside a document.

## 9. Improvement suggestions

1. **OCR for scanned PDFs**, so image-only files can be indexed instead of rejected.
2. **More file types** (DOCX and others) with their own checks.
3. **Background indexing** with a job id, so a big upload does not make the caller wait.
4. **Sentence- or paragraph-aware chunking**, compared against the Day 16 baseline to see if retrieval improves.
5. **Ask the LLM to cite pages** inside its answer, and show conflicting values when the sources disagree.
6. **A larger question set with more unanswerable questions** (including near-topic ones like U1), so that a threshold, or a better abstention method, can be evaluated properly.
7. **Accounts and separate document collections per user.**
8. **Request-size limits and rate limiting** in front of the app, plus logging and monitoring.
9. **Repeat runs and scoring** of answers to measure how much the wording varies and whether correctness is stable.