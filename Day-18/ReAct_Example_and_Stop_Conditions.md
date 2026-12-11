# 5. ReAct Loop, Worked Example and Stop Conditions

## ReAct loop

The plan decides what to research. ReAct decides the next action for the current task.

1. **Reason:** The LLM looks at the task and findings so far and chooses a tool and query.
2. **Act:** The controller validates the call and runs the tool.
3. **Observe:** The result is read; useful findings are stored in the evidence ledger.
4. **Decide:** The coverage check says complete, try again, or mark as a gap.

The system logs the task, action, tool input, short result summary, decision, and reason code. It does not need to store the model's full internal reasoning.

## Worked example: Agentic AI in healthcare

| Pass | Action / observation | State / decision |
|---|---|---|
| T1 – Applications | Web search finds three relevant source excerpts; ledger stores F1–F3. | Coverage rule met; T1 complete. |
| T2 – Benefits | Search finds one usable finding; query refined around clinical outcomes and efficiency; another source found. | Coverage met; T2 complete. |
| T3 – Challenges | RAG returns little evidence; agent switches to web search and refines around privacy/accountability. | Evidence remains thin after task limit; T3 marked gap. |
| Report | Draft uses ledger findings; citation IDs and claim support are checked. | Partial report delivered; challenges are qualified; stop reason: partial. |

## Completion checks

Task completion checks measure minimum evidence coverage, not guaranteed truth or completeness.

An initial example rule might require two relevant findings from distinct sources. Source quality and direct relevance also matter: one strong authoritative source may be more useful than two weak sources. The rule can be configured per task.

## Claim verification

- Code checks that cited finding IDs exist.
- An LLM checks whether each report claim is supported by its cited excerpt.
- Unsupported claims are removed, qualified, or listed as gaps.
- Full-source and snippet-level evidence are distinguished.

This is a safeguard, not a guarantee of factual correctness.

## Stop conditions and initial limits

| Stop reason | When it happens |
|---|---|
| Completed | Every task meets its coverage check and report checks pass. |
| Partial | At least one task is a gap, but a useful sourced report can be delivered. |
| Budget reached | Total tool-call budget is exhausted; report uses collected evidence. |
| Deadline reached | Overall run deadline passes; no new calls are made. |
| Blocked | Clarification is required or tools are unavailable/consistently failing. |

Initial limits to validate by testing:
- Up to 4 tasks in a plan.
- Up to 3 tool calls per task.
- Up to 12 tool calls total.
- 15-second timeout per tool call.
- At most 1 retry for a failed call.
- Overall deadline set in configuration.

Retries count toward the budget. The controller enforces all limits; the LLM cannot change or skip them.
