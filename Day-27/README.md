# AI Hallucination Detection & Self-Verification Engine

**Day 27 – Team Formation & Project Planning**

## Project overview
An evidence-based engine that checks factual claims in LLM-generated answers. It extracts claims, retrieves independent evidence, classifies each claim as **supported**, **contradicted**, or **insufficient evidence**, and attempts evidence-based correction where appropriate.

## Core workflow
Generate an answer → extract claims → retrieve and rank evidence → verify claims → correct and re-verify where needed → return a structured report.

## Proposed stack
Python · Groq API · Tavily · BM25 · semantic retrieval · NLI/LLM-assisted verification · LangGraph · FastAPI · Pydantic · Pytest · Git/GitHub

Technology choices are provisional and subject to free-tier and feasibility checks.

## Project plan
- **Duration:** 6 weeks
- **Sprints:** 3 × 2 weeks
- **Backlog:** 24 tasks (T01–T24)
- **Deliverables:** claim-processing pipeline, evidence retrieval, verification, correction workflow, API integration, and evaluation.

## Documentation
- `docs/01-project-architecture.md` – components, interfaces, and data flow
- `docs/02-sprint-planning.md` – sprint goals, task execution notes, and acceptance criteria
- `docs/04-project-timeline.md` – schedule, milestones, and dependencies
- `docs/05-team-and-git-workflow.md` – responsibilities and collaboration process
- `03-task-priority-table.xlsx` – prioritized project backlog and tracking fields

## Day 27 learning objectives
| Objective | Application |
|---|---|
| Agile | Product backlog, sprint planning, reviews, retrospectives |
| Git collaboration | Feature branches, pull requests, code reviews |
| Architecture design | Modular components and defined data flow |
| Team roles | Clear ownership and cross-team integration |

## Scope note
This is a planning artefact, not an implemented product. It does not claim verified accuracy or production readiness. Company-project notes should be recorded separately using the actual assigned project details.
