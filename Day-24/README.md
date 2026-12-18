# Day 24: Production-ready Multi-Agent Research Assistant

Day 24 builds **on top of Day 23** and does not copy or change it. The five agents, the LangGraph
workflow and the communication log are imported directly from the sibling `Day-23` folder. Day-24
adds only the production layer: a small FastAPI service, pytest tests, structured logging with secret
redaction, environment configuration, Docker packaging and monitoring.

```
AI ML Internship/
├── Day-23/   existing work: read-only, never edited, never copied
└── Day-24/   this folder: only new files
```

## Architecture

```mermaid
flowchart LR
    U([User question]) --> API["FastAPI api.py (Day-24)<br/>POST /research"]
    API --> OBS["observability.py (Day-24)<br/>logging around each agent"]
    OBS --> G["Day-23 LangGraph workflow<br/>research_graph.build_graph"]
    G --> C{Coordinator}
    C --> R[Research] --> C
    C --> A[Analyzer] --> C
    C --> K[Critic] --> C
    C --> W[Writer] --> C
    C --> F([Final report])
    R -.-> RAG[("RAG API :8000")]
    R -.-> T[Tavily web search]
    A -.-> L[Groq LLM]
    K -.-> L
    W -.-> L
```

Day-23 design documents are not repeated here; see `../Day-23/docs/` (responsibility matrix,
workflow, architecture notes).

## How Day-24 reuses Day-23

| Topic | How |
|---|---|
| Imports | `day23_link.py` finds `../Day-23` from its own location (or `$DAY23_PATH`) and appends it to `sys.path`. It must be imported first; `config.py` and the root `conftest.py` do this. |
| Day-23 stays untouched | `day23_link.py` turns off bytecode writing, so Python never creates `__pycache__` in Day-23. Logs are written only inside Day-24 (a log path inside Day-23 is refused). The API never calls Day-23's `run_research.py` or `save()`, which write `runs/`. |
| Logging | `observability.py` wraps each agent before it goes into Day-23's `build_graph`, and logs what Day-23's `run_and_record()` captured. Day-23's own error handling is unchanged. |
| Settings | Day-24's `.env` is loaded before Day-23's `coordinator_agent` reads `GROQ_MODEL` and `RAG_URL`. |
| Dependencies | `requirements.txt` starts with `-r ../Day-23/requirements.txt`. |

## Day-24 files

```
api.py              FastAPI layer: GET /health, POST /research
config.py           environment settings and key checks (never exposes secrets)
day23_link.py       locates and links the sibling Day-23 folder
logging_config.py   logging setup + secret redaction
observability.py    logging around Day-23's agents
tests/              155 offline pytest tests
docs/               deployment checklist, production readiness report
Dockerfile  .dockerignore  .env.example  requirements.txt  requirements-dev.txt  pytest.ini  .coveragerc
```

## Installation

```bash
cd "AI ML Internship/Day-24"
python -m venv .venv
.venv\Scripts\activate            # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt
```

## Environment configuration

Copy `.env.example` to `.env` **inside Day-24** and fill in your keys. `.env` is Git-ignored.

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `GROQ_API_KEY` | yes | none | Groq LLM access |
| `TAVILY_API_KEY` | web / both searches | none | Tavily web search |
| `GROQ_MODEL` | no | `openai/gpt-oss-20b` | model name |
| `RAG_URL` | no | `http://127.0.0.1:8000` | Day 17 RAG API |
| `LOG_LEVEL` | no | `INFO` | DEBUG, INFO, WARNING, ERROR, CRITICAL |
| `LOG_FILE` | no | `logs/app.log` | log file (inside Day-24 only) |
| `DAY23_PATH` | no | `../Day-23` | only if Day-23 is not the sibling folder (the Docker image sets it) |

## Running

Start the RAG API first (port 8000), then from the Day-24 folder:

```bash
uvicorn api:app --port 8001
```

Interactive docs: http://localhost:8001/docs. (The original command-line runner is still
`python run_research.py "..."` inside Day-23; Day-24 never runs it.)

## API

### `GET /health`
Always 200 while the process is alive. `status` is `ok`, or `degraded` if `GROQ_API_KEY` is missing.
Shows uptime, non-secret configuration (including where Day-23 was found) and in-memory counters.

### `POST /research`
Body `{"question": "..."}` (3 to 1000 characters, surrounding spaces trimmed).

```bash
curl -X POST http://localhost:8001/research -H "Content-Type: application/json" \
     -d '{"question": "What benefits does our employee handbook give full-time staff?"}'
```

Response fields: `question`, `status`, `revision_count`, `report`, `errors`, `trace`.

| Code | Meaning |
|---|---|
| 200 | Workflow finished: `approved`, `needs_manual_review` or `insufficient_evidence` (check `status`) |
| 422 | Invalid input |
| 502 | An agent failed; redacted errors in `detail` |
| 503 | Required environment variable missing (name shown, never a value) |
| 500 | Unexpected error; generic message, details in the log |

`needs_manual_review` is not an approval; the report lists its limitations. Research runs one at a
time (a lock), because Day-23's `run_and_record()` captures printed output process-wide.

## Testing

```bash
pytest -v
pytest --cov=. --cov=../Day-23 --cov-report=term-missing
```

All tests are offline (Groq, Tavily and the RAG API are faked). Besides testing the agents, workflow,
API and logging, the suite guards the reuse rules:

- **Day-23 is never modified:** a session-wide check fingerprints every Day-23 file and folder before and after the run and fails on any difference. Other tests prove, with a positive control, that Python bytecode is not written next to Day-23.
- **Imports resolve to the sibling Day-23:** every Day-23 module and every Day-23 name used by `api.py` is checked to be loaded from that folder.
- **No duplication:** a detector fails the build if Day-24 holds a copied Day-23 file, a pasted or renamed function, or a pasted block of 6+ lines. It ignores import lines and calls into Day-23, and is itself tested on real copies and on legitimate imports.
- **Docker packaging:** the Dockerfile's explicit file lists are checked against the real import chains.

## Logging

Console plus a rotating `logs/app.log` (1 MB x 3). `INFO` agent started/completed and coordinator
routing, `DEBUG` what each worker agent was handed, `WARNING` revisions, rate-limit retries (Day-23's
printed `[RETRY]` lines) and runs ending in manual review, `ERROR` agent failures with traceback,
`CRITICAL` unexpected workflow failures. API keys and tokens are redacted from every line, including tracebacks.
Agent progress is logged live; coordinator routing and retries are logged when a run finishes.

## Docker

Build from the Day-24 folder, adding the sibling Day-23 as a **named build context**. Day-23's files
go into the image only; nothing is copied into your Day-24 folder.

```bash
cd "AI ML Internship/Day-24"
docker build --build-context day23=../Day-23 -t research-assistant .
docker run --env-file .env -e RAG_URL=http://host.docker.internal:8000 -p 8001:8001 research-assistant
```

- The image receives only the 7 Day-23 modules and `requirements.txt` the service imports (no `.env`, `runs/`, docs or live scripts) and only the 5 Day-24 service files (no tests, no `.env`).
- Needs a Docker version with BuildKit named contexts (current Docker Desktop). On Linux add `--add-host=host.docker.internal:host-gateway`.
- Inside a container `127.0.0.1` is the container itself, so `RAG_URL` must point at the host.
- Runs as a non-root user, has no secrets baked in, and has a `HEALTHCHECK` on `/health` (`docker ps` should show `healthy`).

## Monitoring

`GET /health`, the Docker `HEALTHCHECK`, and `logs/app.log`. Counters are in memory and reset on restart.

## Publishing

Copy only the finished `Day-24` folder into `AI ML Internship Git`, next to its `Day-23`. Before
pushing, run `git status` and confirm `.env` and `logs/` are not listed.

## Known limitations

See [docs/production_readiness_report.md](docs/production_readiness_report.md).


## Verified validation record — 18 December 2026

The following results were recorded on the developer's Windows environment:

- Automated suite: **155 passed**, 0 failed (12.47 seconds).
- Combined statement coverage for Day-24 and the Day-23 modules exercised by the suite: **94%** (1,083 statements; 66 missed).
- Local live integration: Day-24 `POST /research` returned HTTP 200 with `needs_manual_review` after two revisions.
- Docker image: built successfully with the named Day-23 build context. The inspected image contained the required Day-23 runtime modules and the Day-24 service modules; `.env` and tests were not included.
- Container health, Swagger UI and OpenAPI endpoints returned HTTP 200. The container reached the Day-17 RAG API through `host.docker.internal:8000`.
- Docker live integration: `POST /research` returned HTTP 200 with workflow status `approved` after two revisions.

The Docker run also recorded an analyzer evidence gap and a Groq HTTP 429 token-per-minute response; the writer used its documented fallback. `approved` is the workflow's status, not independent proof that every generated claim is correct. Review citations and warnings before relying on the report.

See `docs/production_readiness_report.md` for evidence, known limitations and the controlled-use assessment. See `docs/deployment_checklist.md` for remaining machine-specific checks.
