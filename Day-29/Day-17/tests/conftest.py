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


def upload(client, path):
    with open(path, "rb") as f:
        return client.post("/upload", files={"file": (os.path.basename(path), f)})
