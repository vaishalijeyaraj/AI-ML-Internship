import os
import sys

import pytest
from fastapi.testclient import TestClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(os.path.join(ROOT, ".env"))

from make_test_files import make_all  # noqa: E402


def pytest_collection_modifyitems(config, items):
    if not os.getenv("GROQ_API_KEY"):
        skip = pytest.mark.skip(reason="no GROQ_API_KEY set")
        for item in items:
            if "live" in item.keywords:
                item.add_marker(skip)


@pytest.fixture(scope="session")
def files(tmp_path_factory):
    folder = make_all(str(tmp_path_factory.mktemp("test_files")))
    return lambda name: os.path.join(folder, name)


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """A fresh app with its own empty Chroma store for every test."""
    monkeypatch.setenv("CHROMA_PATH", str(tmp_path / "chroma"))
    import main
    monkeypatch.setattr(main, "CHROMA_PATH", str(tmp_path / "chroma"))
    with TestClient(main.app) as c:
        yield c


def upload(client, path, version="v1"):
    """Upload a file to /v1/upload (default) or /v2/upload."""
    with open(path, "rb") as f:
        return client.post(f"/{version}/upload", files={"file": (os.path.basename(path), f)})


def doc_id_of(path):
    """The doc_id the API will give this file (first 12 characters of its SHA-256)."""
    import hashlib
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:12]


@pytest.fixture()
def fast_fake_llm(monkeypatch):
    """Use the fake LLM (answers instantly) so tests need no Groq key and no internet."""
    monkeypatch.setenv("FAKE_LLM_DELAY", "0")


def make_client(tmp_path, monkeypatch, name="chroma"):
    """A TestClient on its own empty store, for tests that must set environment variables BEFORE start-up."""
    import main
    monkeypatch.setenv("CHROMA_PATH", str(tmp_path / name))
    monkeypatch.setattr(main, "CHROMA_PATH", str(tmp_path / name))
    return TestClient(main.app)
