"""Central logging setup with secret redaction.

All application loggers live under the name "research" (research.api, research.agents,
research.workflow). Call setup_logging() once at start-up.
Levels: DEBUG detail | INFO agent started/completed | WARNING retries, revisions, weak results |
        ERROR an agent or API call failed | CRITICAL app-level failure.
Log files are only ever written inside Day-24; a path inside Day-23 is refused.
"""
import logging
import os
import re
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from day23_link import DAY24_DIR, inside_day23

SECRET_ENV_NAMES = ("GROQ_API_KEY", "TAVILY_API_KEY")
PATTERNS = (
    re.compile(r"gsk_[A-Za-z0-9]{8,}"),            # Groq keys
    re.compile(r"tvly-[A-Za-z0-9_\-]{8,}"),        # Tavily keys
    re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{8,}"),
    re.compile(r"(?i)\b(api[_-]?key|token|secret|password)\b(\s*[=:]\s*)\S+"),
)
FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def redact(text: str) -> str:
    """Remove anything that looks like a credential, plus the real key values."""
    text = str(text)
    for name in SECRET_ENV_NAMES:
        value = os.getenv(name, "")
        if len(value) >= 8:
            text = text.replace(value, "[REDACTED]")
    for pattern in PATTERNS:
        if pattern.groups >= 2:
            text = pattern.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
        else:
            text = pattern.sub("[REDACTED]", text)
    return text


class RedactingFormatter(logging.Formatter):
    """Redacts the final line, so messages AND tracebacks are both cleaned."""

    def format(self, record: logging.LogRecord) -> str:
        return redact(super().format(record))


def setup_logging(level: str | None = None, log_file: str | None = None) -> logging.Logger:
    """Idempotent: calling it twice does not add duplicate handlers."""
    logger = logging.getLogger("research")
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()

    name = (level or os.getenv("LOG_LEVEL", "INFO")).upper()
    logger.setLevel(getattr(logging, name, logging.INFO))
    formatter = RedactingFormatter(FORMAT)

    console = logging.StreamHandler(sys.stderr)  # stderr: Day-23's stdout capture stays untouched
    console.setFormatter(formatter)
    logger.addHandler(console)

    path = Path(log_file or os.getenv("LOG_FILE", "logs/app.log"))
    path = path if path.is_absolute() else DAY24_DIR / path
    if inside_day23(path):
        logger.warning("refusing to write logs inside Day-23 (%s); logging to console only", path)
        return logger
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(path, maxBytes=1_000_000, backupCount=3, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except OSError as error:  # read-only disk etc.: keep running with console logs
        logger.warning("file logging disabled: %s", error)
    return logger
