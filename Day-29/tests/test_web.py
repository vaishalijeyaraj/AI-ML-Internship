import subprocess, sys
from pathlib import Path

SERVICE = Path(__file__).resolve().parents[1] / "research" / "Day-24"
SCRIPT = """
import sys, types
if "langgraph.graph" not in sys.modules:
    lg=types.ModuleType("langgraph"); graph=types.ModuleType("langgraph.graph")
    graph.END="__end__"; graph.START="__start__"
    class StateGraph: pass
    graph.StateGraph=StateGraph; lg.graph=graph
    sys.modules["langgraph"]=lg; sys.modules["langgraph.graph"]=graph
if "groq" not in sys.modules:
    groq=types.ModuleType("groq")
    class Groq: pass
    class RateLimitError(Exception): pass
    groq.Groq=Groq; groq.RateLimitError=RateLimitError
    sys.modules["groq"]=groq
import time, api
from fastapi.testclient import TestClient
def fake(q):
    return {"status": "needs_manual_review", "revision_count": 1, "report": "r", "errors": [],
            "trace": [], "findings": [{"source_reference": "ref", "text": "t"}]}
api.app.dependency_overrides[api.get_runner] = lambda: fake
c = TestClient(api.app)
assert "Research Assistant" in c.get("/").text
job = c.post("/jobs", json={"question": "hello"}).json()["job_id"]
for _ in range(50):
    data = c.get("/jobs/" + job).json()
    if data["state"] != "running": break
    time.sleep(0.05)
assert data["result"]["status"] == "needs_manual_review"
assert data["result"]["evidence"][0]["text"] == "t"
"""

def test_page_and_job():
    r = subprocess.run([sys.executable, "-c", SCRIPT], cwd=SERVICE, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


SCRIPT_DOCUMENTS = r"""
import sys, types
if "langgraph.graph" not in sys.modules:
    lg=types.ModuleType("langgraph"); graph=types.ModuleType("langgraph.graph")
    graph.END="__end__"; graph.START="__start__"
    class StateGraph: pass
    graph.StateGraph=StateGraph; lg.graph=graph
    sys.modules["langgraph"]=lg; sys.modules["langgraph.graph"]=graph
if "groq" not in sys.modules:
    groq=types.ModuleType("groq")
    class Groq: pass
    class RateLimitError(Exception): pass
    groq.Groq=Groq; groq.RateLimitError=RateLimitError
    sys.modules["groq"]=groq
from types import SimpleNamespace
import requests, api
from fastapi.testclient import TestClient

calls=[]
def fake_request(method, url, **kwargs):
    calls.append((method, url, kwargs))
    if method == "GET": payload={"count": 1, "documents": [{"doc_id":"abc123", "filename":"handbook.pdf", "file_type":"pdf", "chunks":4}]}
    elif method == "POST": payload={"message":"Uploaded and indexed.", "doc_id":"def456", "filename":"notes.txt", "chunks":2, "duplicate":False}
    else: payload={"message":"Deleted.", "doc_id":"abc123"}
    return SimpleNamespace(ok=True, status_code=200, json=lambda:payload)
api.requests.request=fake_request
c=TestClient(api.app)
assert c.get("/documents").json()["documents"][0]["filename"] == "handbook.pdf"
r=c.post("/documents", files={"file":("notes.txt",b"hello", "text/plain")})
assert r.status_code == 200 and r.json()["chunks"] == 2
assert calls[1][0] == "POST" and calls[1][1].endswith("/upload")
assert calls[1][2]["files"]["file"][0] == "notes.txt"
assert c.delete("/documents/abc123").status_code == 200
assert calls[2][0] == "DELETE" and calls[2][1].endswith("/documents/abc123")
assert c.post("/documents", files={"file":("large.txt",b"x"*(10*1024*1024+1),"text/plain")}).status_code == 413
"""

def test_document_upload_list_and_delete_proxy_to_rag():
    r = subprocess.run([sys.executable, "-c", SCRIPT_DOCUMENTS], cwd=SERVICE, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
