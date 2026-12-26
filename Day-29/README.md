# Multi-Agent Research Assistant

A five-agent research assistant that investigates questions using internal documents, web sources,
or both, depending on the Coordinator's decision. It writes claims from the evidence, checks them
and produces a report with sources.

Built on Days 22-24 (agents, API, tests) and the Day 17 RAG API. Day 29 added a web interface,
document upload, source-aware checking and repeated-gap detection. Earlier folders are unchanged.

## Features
- Upload, list and remove PDF or TXT documents (up to 10 MB)
- Live agent activity, report, sources, and report/result download
- Open a saved result without calling any model
- Status: approved, needs manual review, or insufficient evidence

## Technology
Python, FastAPI, LangGraph, Groq (`openai/gpt-oss-20b`), Tavily, Chroma, `all-MiniLM-L6-v2`,
HTML, CSS and JavaScript.

## Setup
Needs Groq and Tavily API keys. Never commit `.env` files.

```bash
pip install -r Day-17/requirements.txt
pip install -r research/Day-24/requirements.txt
copy Day-17\.env.example Day-17\.env
copy research\Day-24\.env.example research\Day-24\.env
```
Fill in the keys, then use two terminals.

```bash
cd Day-17
python -m uvicorn main:app --port 8000
```

```bash
cd research\Day-24
python -m uvicorn api:app --port 8001
```
Open http://localhost:8001/ and upload a document.

## API (port 8001)
| Method and path | Purpose |
|---|---|
| GET / | Web interface |
| GET /health | Service and configuration check (does not test Groq, Tavily or RAG) |
| GET, POST /documents | List or upload documents |
| DELETE /documents/{doc_id} | Remove a document |
| POST /jobs, GET /jobs/{job_id} | Start a run and follow its progress |
| POST /research | Run and wait for the result |

## Tests
Offline tests use fake services to check application logic without API costs. **155 Day-24 tests and 9 Day-29 tests passed on the project laptop.**

```bash
python -m pytest tests
cd research\Day-24
python -m pytest
```

## Live results (26 December 2026)
| Question type | Result | Time | What checking found |
|---|---|---|---|
| Handbook and web, with an opinion part | needs manual review | 6 min 7 s | No web sources; one part unanswerable |
| Handbook and web comparison | approved | 3 min 23 s | **Wrong**: one university's table called industry figures |
| Same comparison after the fixes | approved | 7 min 16 s | Industry figures right; handbook part contradicted itself |
| One uploaded document | approved | about 20 s | Answer correct; summary repeated a sentence (since fixed) |

The questions differ, so the times are not a speed comparison.

## Limitations
- Approval is an automated check, not proof. Claims are checked one at a time, so contradictions
  between claims can pass.
- Web pages are filtered for relevance, not reliability.
- Groq rate limits can add long waits.
- Runs are kept in memory and lost on restart. One run at a time. No login; local use only.
- Upload and remove wait while a run is in progress.
- The Docker setup has not been re-tested with the web interface.

## Future improvements
Check claims against each other, prefer official sources, save run history, add login.
