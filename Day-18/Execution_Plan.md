# 4. Execution Plan with Decisions and Fallbacks

| Step | What happens | Decision | Failure or fallback |
|---|---|---|---|
| 1. Receive and understand request | Backend checks input is not empty or too long; LLM identifies topic, scope, and desired output. | Is the request clear enough to research? | Ask one clarifying question or state a narrow assumption. |
| 2. Create plan | LLM returns structured tasks, up to four, with preferred tool and evidence coverage check. | How many tasks are needed, and which tool is preferred? | Retry plan generation once. |
| 3. Validate plan and initialize | Code validates plan; controller creates task state and an empty ledger. | Accept or reject the plan? | Request correction; if still invalid, use a safe fallback or ask the user. |
| 4. Select task | Controller selects the next eligible task whose dependencies are satisfied. | Is a task eligible and is budget available? | Stop with a clear reason if none is eligible. |
| 5. Reason | LLM selects a tool and query based on the task and evidence so far. | Use preferred tool or fallback tool? | Controller rejects unknown tools or malformed arguments. |
| 6. Act | Controller validates arguments, runs the tool with a timeout, and counts the call. | Is the call allowed and within budget? | Retry a failed call once; then record failure. |
| 7. Observe and store | LLM extracts relevant findings; program stores excerpt and source metadata in the ledger. | Is the result relevant and usable? | If no useful evidence, record that outcome and continue within budget. |
| 8. Check task coverage | Controller checks the task's evidence coverage rule. | Complete, try again, or mark gap? | Refine query or switch tool while attempts remain; otherwise mark gap. |
| 9. Check overall coverage | Controller identifies completed tasks and gaps. | Is there enough evidence for a useful report? | Return a limited result or blocked status if evidence is insufficient overall. |
| 10. Draft and check report | LLM drafts from ledger findings and cites finding IDs; code checks IDs; LLM checks claim support. | Keep, qualify, remove, or flag each claim? | If the check fails, return an evidence list with a caveat. |
| 11. Deliver and stop | Return report, sources, gaps, uncertainty, and stop reason. | Run ends. | Show error and any evidence gathered so far. |

## Controller behavior

After a task completes or is marked as a gap, the controller returns to task selection. The ReAct loop operates only on the current task. If the overall call budget or deadline is reached, the controller stops further tool calls and proceeds to coverage and reporting.
