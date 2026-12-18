# Deployment Checklist

Legend: [x] verified with the evidence recorded on 18 December 2026 | [ ] still requires a separate check or operational decision.

## 0. Day-23 reuse and integrity
- [x] Day-24 imports the Day-23 modules from the sibling folder; it does not maintain copied source files in the Day-24 project.
- [x] Automated tests verify import resolution, no-duplication rules and Day-23 write protections.
- [x] Day-23 integrity guard is included in the automated test suite.
- [x] Docker image inspection confirmed the required Day-23 runtime modules were packaged from the named build context.
- [ ] Run `git status` in both the development and Git-tracked Day-23 folders and confirm no unintended changes. The test suite's guard is useful evidence but does not replace checking your actual Git working trees.

## 1. Automated and live testing
- [x] Agent unit tests: 36.
- [x] Workflow tests: 15.
- [x] API tests: 28.
- [x] Observability tests: 18.
- [x] Retry and wiring tests: 6.
- [x] Day-23 link/integrity tests: 20.
- [x] Docker configuration tests: 16.
- [x] Duplication tests: 9.
- [x] Existing Day-23 regression checks: 7.
- [x] Windows run: `pytest` — **155 passed**, 0 failed.
- [x] Windows coverage run: **94% combined coverage**, 1,083 statements, 66 missed, across Day-24 and the Day-23 modules exercised by the tests.
- [x] Local live integration: Day-17 RAG API and Day-24 API both ran; `POST /research` returned HTTP 200, workflow status `needs_manual_review`, revision count 2.
- [x] Docker live integration: `POST /research` returned HTTP 200, workflow status `approved`, revision count 2.
- [ ] Repeat live integration after material changes to the code, prompts, model or dependencies. Live LLM outputs can vary between runs.

## 2. Logging and observability
- [x] Central logging configuration and agent-level observability are covered by tests.
- [x] Secret redaction and retry capture are covered by tests.
- [x] Docker and local runs produced service logs; the Docker research run recorded an analyzer evidence gap and a Groq HTTP 429 rate-limit event.
- [ ] Use `LOG_LEVEL=INFO` or `WARNING` in a deployed environment; enable DEBUG only for diagnosis.
- [ ] Decide where logs will be retained, who can access them and how long they are kept.
- [ ] Configure alerting for repeated ERROR/CRITICAL events and failed workflow counts.

## 3. Environment variables and secrets
- [x] `.env.example` documents the required configuration with placeholders.
- [x] `.env` is excluded from the Docker image and is intended to remain Git-ignored.
- [x] Local and Docker health responses showed the expected non-secret configuration state.
- [ ] Create a separate `.env` or secret-store configuration for each deployment environment.
- [ ] Confirm `.env`, real keys, tokens and private logs are absent from Git staging before pushing.
- [ ] Rotate any credential that was ever exposed in a chat, screenshot, log or commit.

## 4. Docker build and runtime
- [x] `docker build --build-context day23=../Day-23 -t research-assistant .` completed successfully on Docker Desktop.
- [x] Image inspection confirmed the required Day-23 runtime modules and Day-24 service modules were present; tests and `.env` were not included.
- [x] Container started Uvicorn on `0.0.0.0:8001` and reported healthy.
- [x] `/health`, `/docs` and `/openapi.json` returned HTTP 200.
- [x] Container-to-host connectivity to Day-17 `http://host.docker.internal:8000/documents` returned HTTP 200.
- [x] Docker live research request completed with HTTP 200 and workflow status `approved`.
- [ ] For deployment on another host, repeat the build and connectivity checks in that host's environment; host networking differs across operating systems and environments.

## 5. Documentation and release hygiene
- [x] README describes architecture, sibling-folder reuse, setup, configuration, API, tests, Docker and publishing.
- [x] Production readiness report records the Windows and Docker validation evidence and remaining limitations.
- [x] Deployment checklist records completed checks separately from outstanding operational tasks.
- [ ] Re-read the README commands from a clean checkout before publishing.
- [ ] Confirm the Git-tracked Day-24 folder is updated without modifying or copying over Day-23.

## 6. Security and production controls
- [x] Input validation and generic/redacted error handling are covered by automated tests.
- [x] Docker image runs as a non-root user and does not contain `.env`.
- [ ] Add API authentication before exposing the service beyond localhost or a trusted gateway.
- [ ] Add rate limiting and request/concurrency controls to protect Groq and Tavily quotas.
- [ ] Add request timeouts and a deliberate strategy for upstream failures.
- [ ] Pin all direct and transitive dependencies for reproducible deployment; run dependency audits regularly.
- [ ] Re-run `pip-audit` against the exact release dependency set. Any earlier audit is only a point-in-time result.

## 7. Monitoring and operational readiness
- [x] `/health` liveness endpoint and Docker `HEALTHCHECK` are implemented and returned healthy during the test run.
- [ ] Remember that `/health` does not establish that Groq or the Day-17 RAG API is reachable; monitor upstream failures separately.
- [ ] Persist metrics outside process memory if historical monitoring is required; current counters reset on restart.
- [ ] Define operational alerts and an owner for investigating failed runs, rate limits and degraded upstream services.

## Release decision

**Suitable for a controlled demonstration or localhost evaluation. Not approved for unrestricted public exposure** until authentication, rate limiting, timeouts and operational monitoring are addressed. The live Docker run returned `approved`, but also recorded an analyzer evidence gap and a Groq 429 fallback warning; review the report's citations and warnings rather than treating the status as a guarantee of factual correctness.
