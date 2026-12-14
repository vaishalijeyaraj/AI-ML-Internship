# Day 20 Deliverables: AI Tools and Function Calling
## 2. Function Calling Documentation

**Vaishali J · AI Internship · 14 December 2026**

The model never runs code. It asks for a tool by name with arguments, and Python decides whether to run it.

1. Python sends the question and the tool schemas to Groq.
2. Groq answers, or returns a tool name and JSON arguments.
3. Python checks the name and required arguments.
4. Python runs the function and sends the result back.
5. Groq calls another tool or writes the answer.

## Example Schema

```json
{
  "name": "calculator",
  "description": "Does exact arithmetic. Use it for any calculation.",
  "parameters": {
    "type": "object",
    "properties": {
      "expression": {
        "type": "string"
      }
    },
    "required": ["expression"]
  }
}
```

Every tool returns `{"ok": true, "result": ...}` or `{"ok": false, "error": ...}`.

## Tool Inputs and Safety Rules

| Tool | Input | Safety rule |
|---|---|---|
| Calculator | expression | Whitelisted operators, no `eval()` |
| Date | operation, dates, days | Today comes from the system clock |
| File Reader | file name | Data folder only; CSV shows a preview |
| Data Analyzer | CSV file, operation, columns | Data folder only |
| Database | operation, customer ID | Fixed parameterized queries, read-only |
| Weather | city | 10-second timeout |
| Web Search | query, time range | 15-second timeout |
| Email | recipient, subject, body | Saves a draft; cannot send |
| Company Search | query | Sample documents; Python adds the source file |

## Agent Limits

- Five tool calls per request.
- A failed call is not repeated unchanged.
- Unknown tools are rejected.
- Private email fields are hidden in the log.
