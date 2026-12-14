# Day 20 Deliverables: AI Tools and Function Calling
## 1. Tool Selection Matrix

**Vaishali J · AI Internship · 14 December 2026**

Each request was run 3 times with `openai/gpt-oss-20b`. All 36 runs picked the expected tools. The script checks tool choice and, for some rows, key text in the answer. It does not prove every answer is correct.

| User Request | Tool | Why this tool | Result |
|---|---|---|---:|
| What is 18% of 4500? | Calculator | Exact arithmetic | 3/3 |
| Latest news on AI agents | Web Search | Needs current information | 3/3 |
| Show orders from customer 102 | Database | Stored records | 3/3 |
| What does notes.txt say? | File Reader | A named file | 3/3 |
| Weather in Coimbatore | Weather | Live data | 3/3 |
| Draft a leave email to hr@example.com for this Friday | Email | Writing a draft | 3/3 |
| How many days until 31 December? | Date | Date arithmetic | 3/3 |
| Average revenue in sales.csv | Data Analyzer | Calculation on every row | 3/3 |
| What is our leave policy? | Company Search | Answer is in company documents | 3/3 |
| Total sales.csv and draft an email | Data Analyzer, then Email | The total goes into the draft | 3/3 |
| Find the casual leave policy and draft a summary | Company Search, then Email | Search first, then write | 3/3 |
| What is Python? | No tool | The model can answer directly | 3/3 |
