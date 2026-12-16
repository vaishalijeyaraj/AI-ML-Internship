"""Phase 3, step 1: the Coordinator's planning step, using Groq.

Run:  python coordinator_agent.py
First runs offline checks with a fake model, then two real Groq calls.
(Start the RAG API first so it can see your document names.)
"""
import json
import os
import urllib.request
from pathlib import Path
from types import SimpleNamespace

from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
for folder in (HERE, HERE.parent / "Day-20", HERE.parent / "Day-16"):
    load_dotenv(folder / ".env")

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
ATTEMPTS = 2
RAG_URL = os.getenv("RAG_URL", "http://127.0.0.1:8000").rstrip("/")
SOURCE_SCOPES = ("internal", "web", "both")

SYSTEM_PROMPT = """You are the Coordinator of a research team.
Split the user's question into 3 to 5 sub-questions that can each be searched.
Rules:
- Each sub-question covers a different part of the question.
- Each one makes sense on its own: name the topic, do not write "it" or "this".
- Stay within what the user asked. Do not answer the questions.
- Do not assume what the uploaded documents contain.

Also choose source_scope:
- "internal": about the user's own organisation or uploaded documents
  (words like "our", "my company", "the handbook").
- "web": general or public information.
- "both": compares or combines the two.
A question about the user's own organisation is never "web".

Return only JSON in this form:
{"sub_questions": ["...", "..."], "source_scope": "internal"}"""


def list_documents() -> list[str]:
    try:
        with urllib.request.urlopen(f"{RAG_URL}/documents", timeout=10) as response:
            return [d["filename"] for d in json.load(response)["documents"]]
    except (OSError, ValueError, KeyError):
        return []  # API is off: an internal search will report the error later


def parse_sub_questions(raw: str) -> list[str]:
    """Check the model's output in code instead of trusting it."""
    data = json.loads(raw)
    items = data.get("sub_questions") if isinstance(data, dict) else None
    if not isinstance(items, list) or not all(isinstance(i, str) for i in items):
        raise ValueError("expected a list of strings under 'sub_questions'")

    unique = {}
    for item in items:
        text = item.strip()
        if text:
            unique.setdefault(text.lower(), text)
    questions = list(unique.values())

    if len(questions) < 3:
        raise ValueError(f"only {len(questions)} usable sub-questions, need at least 3")
    return questions[:5]


def parse_plan(raw: str) -> dict:
    questions = parse_sub_questions(raw)
    scope = json.loads(raw).get("source_scope")
    if scope not in SOURCE_SCOPES:
        raise ValueError(f"source_scope must be one of {SOURCE_SCOPES}, got {scope!r}")
    return {"sub_questions": questions, "source_scope": scope}


def plan_research(question: str, client=None, documents=None) -> dict:
    question = question.strip()
    if not question:
        raise ValueError("the question is empty")
    if client is None:
        from groq import Groq

        client = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=30)

    if documents is None:
        documents = list_documents()
    listing = ", ".join(documents) or "(list unavailable)"
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Uploaded documents: {listing}\nQuestion: {question}"},
    ]
    for attempt in range(1, ATTEMPTS + 1):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0,
            response_format={"type": "json_object"},
        )
        try:
            return parse_plan(response.choices[0].message.content or "")
        except ValueError as error:  # includes invalid JSON
            if attempt == ATTEMPTS:
                raise
            messages.append(
                {"role": "user", "content": f"That was invalid: {error}. Return correct JSON."}
            )


# ---------- Offline checks with a fake model ----------
def fake_client(*replies):
    remaining = list(replies)

    def create(**_):
        message = SimpleNamespace(content=remaining.pop(0))
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))


def expect_error(label, question, client):
    try:
        plan_research(question, client, documents=[])
    except ValueError as error:
        print(f"[PASS] {label}: rejected ({error})")
    else:
        raise AssertionError(f"{label}: should have been rejected")


def offline_checks():
    def reply(questions, scope="web"):
        return json.dumps({"sub_questions": questions, "source_scope": scope})

    def plan(*replies):
        return plan_research("x", fake_client(*replies), documents=[])

    good = reply(["A?", "B?", "C?"], "internal")
    assert plan(good) == {"sub_questions": ["A?", "B?", "C?"], "source_scope": "internal"}
    print("[PASS] Valid plan accepted")
    assert len(plan(reply([f"Q{i}?" for i in range(8)]))["sub_questions"]) == 5
    print("[PASS] More than 5 is cut to 5")
    assert plan("not json", good)["source_scope"] == "internal"
    print("[PASS] Bad output is retried once")
    wrong = reply(["A?", "B?", "C?"], "internet")
    expect_error("Invalid scope", "x", fake_client(wrong, wrong))
    repeated = reply(["A?", "a?", "B?"])
    expect_error("Duplicates", "x", fake_client(repeated, repeated))
    expect_error("Empty question", "   ", fake_client())


if __name__ == "__main__":
    offline_checks()
    for question in (
        "How are AI agents being used in banking, and what are the risks?",
        "What benefits does our employee handbook give full-time staff?",
        "How does our handbook's vacation policy compare with common industry practice?",
    ):
        plan = plan_research(question)
        print(f"\nQuestion: {question}\nsource_scope: {plan['source_scope']}")
        for number, sub_question in enumerate(plan["sub_questions"], 1):
            print(f"  {number}. {sub_question}")
