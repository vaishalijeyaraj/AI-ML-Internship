"""Makes the sibling Day-23 folder importable, WITHOUT copying or modifying it.

Day-24 reuses Day-23's real modules (research_graph, the five agents, communication_log).
This file must be imported before any Day-23 module. It:
  1. turns off bytecode writing, so Python never creates __pycache__ inside Day-23;
  2. finds Day-23 next to this folder (or at $DAY23_PATH, used inside Docker);
  3. appends it to sys.path (appended, so a Day-24 file can never be silently shadowed by it);
  4. fails early with a clear message if Day-23 is not where it should be.
"""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # must happen before the first Day-23 import

DAY24_DIR = Path(__file__).resolve().parent
DAY23_DIR = Path(os.environ.get("DAY23_PATH") or DAY24_DIR.parent / "Day-23").resolve()

# The Day-23 modules that Day-24 imports (directly or through each other).
DAY23_MODULES = (
    "analyzer_agent", "communication_log", "coordinator_agent", "critic_agent",
    "research_agent", "research_graph", "writer_agent",
)


class Day23NotFound(RuntimeError):
    """Day-23 is missing or incomplete. The message says where it looked."""


def _check() -> None:
    if not DAY23_DIR.is_dir():
        raise Day23NotFound(
            f"Day-23 folder not found at {DAY23_DIR}. Day-24 expects it next to Day-24 "
            "(AI ML Internship/Day-23), or set the DAY23_PATH environment variable."
        )
    missing = [m for m in DAY23_MODULES if not (DAY23_DIR / f"{m}.py").is_file()]
    if missing:
        raise Day23NotFound(f"Day-23 at {DAY23_DIR} is missing: {', '.join(m + '.py' for m in missing)}")


def inside_day23(path) -> bool:
    """True if the path is Day-23 itself or anywhere inside it."""
    resolved = Path(path).resolve()
    return resolved == DAY23_DIR or DAY23_DIR in resolved.parents


_check()
if str(DAY23_DIR) not in sys.path:
    sys.path.append(str(DAY23_DIR))
