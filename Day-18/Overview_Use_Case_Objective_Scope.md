# 1. Introduction, Use Case, Objective and Scope

## Agent overview

An AI agent is a program that uses a Large Language Model (LLM) to decide what to do next, calls tools to do it, reads the result, and repeats until the goal is reached.

This Research Assistant turns a question into a checked plan, researches it using tools, stores source-linked evidence, and produces a short report. The guiding rule is: **the LLM proposes and decides; the program validates, executes, tracks state, enforces limits, and checks outputs.**

The design is intentionally small. It focuses on useful agent-engineering foundations rather than production-scale infrastructure or extra features.

## Concepts demonstrated

- **AI agent:** LLM + tools + a loop that decides the next action.
- **Planning:** turning a research question into structured tasks the program can validate and execute.
- **Tool usage:** calling approved tools with checked inputs instead of guessing.
- **Agent workflow:** a controlled process with state, a loop, and clear stop conditions.
- **ReAct:** Reason, Act, Observe, then decide what to do next.

## Use case and problem

Manual research requires searching many sources, reading them, checking coverage, and writing a report. A one-shot chatbot answer may miss parts of the question or make claims without adequate support.

The agent turns a research question into a validated plan, gathers evidence with tools, stores each finding with its source, and writes a short report in which claims are checked against that evidence. If something cannot be established, the report says so.

## Example query

> “Compare the applications, benefits and challenges of Agentic AI in healthcare, using credible sources.”

The agent:
1. Creates tasks for applications, benefits, and challenges.
2. Researches each task with an appropriate tool and stores findings with sources.
3. Checks evidence coverage and adapts within limits if evidence is weak.
4. Writes a report and removes, qualifies, or flags claims that the evidence does not support.

## Objective

Turn a research question into a validated plan, execute it with tools, keep evidence linked to sources, and produce a short report where claims are supported or explicitly marked as uncertain or gaps.

## Users

Employees, students, analysts, and project teams who need organized, checkable background research.

## Scope
- Validate and understand a plain-English research question.
- Generate a structured plan and validate it in code.
- Use Web Search and an internal RAG API.
- Track task status, attempts, and budgets in program state.
- Store findings with source details.
- Check task-level evidence coverage.
- Refine a query or switch tools when evidence is weak.
- Check report claims against stored evidence.
- Stop with a clear reason.

