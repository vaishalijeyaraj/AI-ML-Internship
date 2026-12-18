"""Detects real source-code duplication between two folders, and ignores legitimate imports.

Four independent signals (any one flags a problem):
  1. the same .py file name exists in both folders;
  2. a file with identical content;
  3. a function or class (5+ lines) whose code is identical, even if it was renamed;
  4. a run of 6+ consecutive identical code lines.
Import lines, comments, docstring-only lines, blank lines and very short lines are never counted, so
`from research_graph import build_graph` and calling Day-23's functions are NOT duplication.
"""
import ast
import hashlib
import re
from pathlib import Path

WINDOW = 6          # consecutive identical code lines that count as a copy
MIN_DEF_LINES = 5   # smallest function/class considered a copy when identical
SKIP_DIRS = {"__pycache__", ".git", ".venv", "venv", ".pytest_cache", "node_modules", "htmlcov"}
PUNCTUATION_ONLY = re.compile(r"^[\s\(\)\[\]\{\},:]*$")


def python_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.py") if not SKIP_DIRS & set(p.relative_to(root).parts))


def code_lines(text: str) -> list[str]:
    """Meaningful code lines only: no imports, comments, docstring markers or tiny lines."""
    lines = []
    for raw in text.splitlines():
        line = " ".join(raw.split())
        if (len(line) < 12 or line.startswith(("#", "import ", "from ", '"""', "'''"))
                or PUNCTUATION_ONLY.match(line)):
            continue
        lines.append(line)
    return lines


def definition_hashes(text: str) -> dict[str, str]:
    """{hash: description} for every function/class of MIN_DEF_LINES+ lines, with and without its name."""
    hashes = {}
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return hashes
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if (node.end_lineno - node.lineno + 1) < MIN_DEF_LINES:
                continue
            same_name = ast.dump(node, annotate_fields=False)
            renamed = ast.dump(_without_name(node), annotate_fields=False)
            hashes[hashlib.sha256(same_name.encode()).hexdigest()] = f"{node.name} (identical)"
            hashes[hashlib.sha256(renamed.encode()).hexdigest()] = f"{node.name} (identical body, renamed)"
    return hashes


def _without_name(node):
    clone = ast.parse(ast.unparse(node)).body[0]
    clone.name = "_"
    return clone


def find_duplicates(source_dir: Path, candidate_dir: Path) -> list[str]:
    """Return human-readable findings; an empty list means candidate_dir copies nothing from source_dir."""
    findings = []
    source = {p: p.read_text(encoding="utf-8", errors="ignore") for p in python_files(source_dir)}
    candidate = {p: p.read_text(encoding="utf-8", errors="ignore") for p in python_files(candidate_dir)}

    source_names = {p.name: p for p in source}
    source_content = {hashlib.sha256(t.encode()).hexdigest(): p for p, t in source.items()}
    source_defs = {}
    source_windows = {}
    for path, text in source.items():
        for digest, label in definition_hashes(text).items():
            source_defs.setdefault(digest, (path.name, label))
        lines = code_lines(text)
        for i in range(len(lines) - WINDOW + 1):
            source_windows.setdefault("\n".join(lines[i:i + WINDOW]), path.name)

    for path, text in candidate.items():
        rel = path.relative_to(candidate_dir)
        if path.name in source_names and path.name != "__init__.py":
            findings.append(f"{rel}: same file name as {source_names[path.name].name} in {source_dir.name}")
        digest = hashlib.sha256(text.encode()).hexdigest()
        if digest in source_content:
            findings.append(f"{rel}: identical content to {source_content[digest].name}")
        for d, label in definition_hashes(text).items():
            if d in source_defs:
                findings.append(f"{rel}: {label} copied from {source_defs[d][0]}")
        lines = code_lines(text)
        reported = set()
        for i in range(len(lines) - WINDOW + 1):
            origin = source_windows.get("\n".join(lines[i:i + WINDOW]))
            if origin and origin not in reported:
                reported.add(origin)
                findings.append(f"{rel}: {WINDOW}+ identical consecutive code lines found in {origin}")
    return sorted(set(findings))
