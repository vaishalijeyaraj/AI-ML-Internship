"""Runs every row of the tool selection matrix 3 times and saves the results."""
import io
import os
import re
import time
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

from agent import ask

RUNS = 3
days_left = str((date(date.today().year, 12, 31) - date.today()).days)

# (request, tools expected in this order, text the answer should contain)
MATRIX = [
    ("What is 18% of 4500?", ["calculator"], "810"),
    ("What is the latest news on AI agents?", ["web_search"], ""),
    ("Show orders from customer 102", ["database_tool"], "Mouse"),
    ("What does notes.txt say?", ["file_reader"], "Friday"),
    ("What is the weather in Coimbatore?", ["weather_tool"], "Coimbatore"),
    ("Draft a leave email to hr@example.com for this Friday", ["email_tool"], ""),
    ("How many days until 31 December?", ["date_tool"], days_left),
    ("What is the average revenue in sales.csv?", ["data_analyzer"], "50000"),
    ("What is our leave policy?", ["company_search"], "12"),
    ("Total the revenue in sales.csv and draft an email with it to manager@example.com",
     ["data_analyzer", "email_tool"], ""),
    ("Find the casual leave policy and draft a summary to team@example.com",
     ["company_search", "email_tool"], ""),
    ("What is Python?", [], "language"),
]


def in_order(expected, used):
    remaining = iter(used)
    return all(tool in remaining for tool in expected)


def plain(text):
    # "50,000" and "50 000" both become "50000"
    return re.sub(r"[^a-z0-9]", "", text.lower())


def run_once(client, model, request, expected, must_contain):
    log = io.StringIO()
    try:
        with redirect_stdout(log):  # capture the [tool] lines
            answer = ask(client, model, request) or ""
    except Exception as error:
        return "ERROR", [], f"{type(error).__name__}: {str(error)[:150]}"
    used = re.findall(r"\[tool\] (\w+)", log.getvalue())
    tools_ok = in_order(expected, used) if expected else not used
    if "email_tool" in used and "email_tool" not in expected:
        tools_ok = False
    if not tools_ok:
        return "WRONG TOOL", used, answer
    if plain(must_contain) not in plain(answer):
        return "CHECK ANSWER", used, answer
    return "PASS", used, answer


def run(client, model, pause=5):
    table = ["| Request | Expected | Run | Result | Tools used |", "|---|---|---|---|---|"]
    details, passed = [], 0
    for request, expected, must_contain in MATRIX:
        for number in range(1, RUNS + 1):
            result, used, answer = run_once(client, model, request, expected, must_contain)
            passed += result == "PASS"
            print(f"{result:13} run {number}: {request}")
            table.append(f"| {request} | {', '.join(expected) or 'no tool'} | {number} "
                         f"| {result} | {', '.join(used) or 'none'} |")
            details.append(f"### {request} (run {number}: {result})\n\n{answer}\n")
            time.sleep(pause)  # avoids hitting the free rate limit
    total = len(MATRIX) * RUNS
    summary = f"Passed {passed} of {total} runs on {date.today()} with {model}."
    Path("results").mkdir(exist_ok=True)
    Path("results/matrix_results.md").write_text(
        "\n".join([summary, "", *table, "", *details]), encoding="utf-8")
    print("\n" + summary + "\nSaved to results/matrix_results.md")


if __name__ == "__main__":
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    run(Groq(timeout=30, max_retries=4), os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"))
