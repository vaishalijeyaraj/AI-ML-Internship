"""Configuration. Settings come from environment variables only; secrets are never exposed.

Order matters here: Day-24's own .env is loaded BEFORE Day-23's coordinator_agent is imported,
because coordinator_agent reads GROQ_MODEL and RAG_URL when it is imported. Values already set
are never overridden by Day-23's own .env loading, so the Day-24 settings win.
"""
import os
from pathlib import Path

import day23_link  # noqa: F401  (must come first: puts Day-23 on the import path)
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

from coordinator_agent import MODEL, RAG_URL  # noqa: E402  (a Day-23 module)

REQUIRED_KEYS = ("GROQ_API_KEY",)
OPTIONAL_KEYS = ("TAVILY_API_KEY",)  # only web / both searches need it


class ConfigError(RuntimeError):
    """A required setting is missing. The message names the setting, never a value."""


def missing_keys(keys=REQUIRED_KEYS) -> list[str]:
    return [key for key in keys if not os.getenv(key, "").strip()]


def require_keys() -> None:
    missing = missing_keys()
    if missing:
        raise ConfigError(f"Missing required environment variable(s): {', '.join(missing)}")


def config_summary() -> dict:
    """Safe to show anywhere: booleans and non-secret settings only."""
    return {
        "groq_api_key_set": not missing_keys(("GROQ_API_KEY",)),
        "tavily_api_key_set": not missing_keys(("TAVILY_API_KEY",)),
        "model": MODEL,
        "rag_url": RAG_URL,
        "log_level": os.getenv("LOG_LEVEL", "INFO").upper(),
        "day23_path": str(day23_link.DAY23_DIR),
    }
