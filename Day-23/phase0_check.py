"""Phase 0: check that Groq, Tavily and the Day 17 RAG API all respond.

Place this file in AI-ML-Internship/Day-22 and run:  python phase0_check.py
API keys are read from .env files and are never printed.
"""
import json
import os
import urllib.request
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
# Earlier values win, so Day-22 overrides the older folders.
for folder in (HERE, HERE.parent / "Day-20", HERE.parent / "Day-16"):
    load_dotenv(folder / ".env")

GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
RAG_URL = os.getenv("RAG_URL", "http://127.0.0.1:8000").rstrip("/")


def check_groq():
    from groq import Groq

    reply = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=30).chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": "Reply with the single word: ready"}],
    )
    text = (reply.choices[0].message.content or "").strip()
    if not text:
        raise RuntimeError("Groq returned an empty answer")
    return f"model={GROQ_MODEL}, answer={text!r}"


def check_tavily():
    from tavily import TavilyClient

    results = TavilyClient(api_key=os.environ["TAVILY_API_KEY"]).search(
        "What is a multi-agent system?", max_results=3
    )["results"]
    if not results:
        raise RuntimeError("Tavily returned no results")
    top = results[0]
    return f"{len(results)} results, first: {top['url']} (score {top.get('score')})"


def check_rag():
    with urllib.request.urlopen(f"{RAG_URL}/openapi.json", timeout=10) as response:
        spec = json.load(response)

    lines = ["API is running. Endpoints:"]
    for path, methods in spec["paths"].items():
        for method in methods:
            lines.append(f"    {method.upper()} {path}")

    lines.append("  Request and response fields:")
    for name, schema in spec.get("components", {}).get("schemas", {}).items():
        lines.append(f"    {name}: {', '.join(schema.get('properties', {}))}")
    return "\n".join(lines)


print("Package versions:")
for package in ("langgraph", "groq", "tavily-python", "python-dotenv"):
    try:
        print(f"  {package}: {version(package)}")
    except PackageNotFoundError:
        print(f"  {package}: NOT INSTALLED")

for label, check in (("Groq", check_groq), ("Tavily", check_tavily), ("RAG API", check_rag)):
    try:
        print(f"\n[PASS] {label}: {check()}")
    except KeyError as error:
        print(f"\n[FAIL] {label}: missing {error} (check your .env file)")
    except Exception as error:
        print(f"\n[FAIL] {label}: {type(error).__name__}: {error}")
