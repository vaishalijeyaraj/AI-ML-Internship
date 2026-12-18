"""The Dockerfile packages Day-23 into the IMAGE only, from a named build context."""
import ast
import posixpath
import re
from pathlib import Path

import pytest

from day23_link import DAY23_DIR, DAY23_MODULES, DAY24_DIR

TEXT = (DAY24_DIR / "Dockerfile").read_text(encoding="utf-8")
JOINED = re.sub(r"\\\s*\n\s*", " ", TEXT)  # join continued lines
COPIES = [line.split() for line in JOINED.splitlines() if line.startswith("COPY")]
FROM_DAY23 = [c for c in COPIES if "--from=day23" in c]
DAY24_COPIES = [c for c in COPIES if "--from=day23" not in c]


def sources(copy):
    return [part for part in copy[1:-1] if not part.startswith("--")]


def _runtime_nodes(tree):
    """Every node that runs when the module is IMPORTED: skips `if __name__ == "__main__":` blocks."""
    stack = list(tree.body)
    while stack:
        node = stack.pop()
        if (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)
                and isinstance(node.test.left, ast.Name) and node.test.left.id == "__name__"):
            continue  # only runs when the file is launched as a script
        yield node
        stack.extend(ast.iter_child_nodes(node))


def local_imports(path: Path, folder: Path) -> set[str]:
    names = set()
    for node in _runtime_nodes(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return {n for n in names if (folder / f"{n}.py").is_file()}


def test_day23_comes_from_a_named_build_context_not_a_copy_in_day24():
    assert "--build-context day23=../Day-23" in TEXT
    assert FROM_DAY23, "no COPY --from=day23 lines"


def test_day23_files_copied_into_the_image_all_exist_and_are_explicit():
    for copy in FROM_DAY23:
        for source in sources(copy):
            assert "*" not in source and source != ".", f"wildcard copy of Day-23: {source}"
            assert (DAY23_DIR / source).is_file(), f"{source} does not exist in Day-23"
            assert not source.startswith(".env") and "runs" not in source


def test_image_gets_every_day23_module_the_service_needs():
    copied = {s.removesuffix(".py") for copy in FROM_DAY23 for s in sources(copy) if s.endswith(".py")}
    needed, queue = set(), list(DAY23_MODULES)
    while queue:  # follow imports between Day-23 modules
        name = queue.pop()
        if name in needed:
            continue
        needed.add(name)
        queue += local_imports(DAY23_DIR / f"{name}.py", DAY23_DIR)
    assert needed <= copied, f"missing from the image: {needed - copied}"


def test_image_gets_every_day24_module_the_service_needs():
    copied = {s.removesuffix(".py") for copy in DAY24_COPIES for s in sources(copy) if s.endswith(".py")}
    needed, queue = set(), ["api"]
    while queue:
        name = queue.pop()
        if name in needed:
            continue
        needed.add(name)
        queue += local_imports(DAY24_DIR / f"{name}.py", DAY24_DIR)
    assert needed <= copied, f"missing from the image: {needed - copied}"


def test_requirements_include_resolves_to_the_copied_day23_requirements():
    first = (DAY24_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines()[0]
    assert first == "-r ../Day-23/requirements.txt"
    resolved = posixpath.normpath(posixpath.join("/app/Day-24", first.split()[1]))
    destinations = [c[-1] for c in FROM_DAY23 if "requirements.txt" in sources(c)]
    assert destinations == [resolved]


def test_no_wildcard_or_secret_copies_from_day24():
    for copy in DAY24_COPIES:
        for source in sources(copy):
            assert source not in (".", "./", "*") and not source.startswith(".env") and source != "tests"


@pytest.mark.parametrize("needle", [
    "# syntax=docker/dockerfile:1", "DAY23_PATH=/app/Day-23", "EXPOSE 8001", "USER appuser",
    "HEALTHCHECK", "--port", "api:app",
])
def test_dockerfile_contains(needle):
    assert needle in TEXT


def test_container_listens_on_8001_not_the_rag_api_port():
    assert "8001" in TEXT and "--port\", \"8000\"" not in TEXT


def test_no_day23_source_file_lives_in_the_day24_folder():
    day23 = {p.name for p in DAY23_DIR.glob("*.py")}
    assert not [p for p in DAY24_DIR.rglob("*.py") if p.name in day23 and ".pytest_cache" not in str(p)]


def test_main_guard_imports_are_not_treated_as_runtime_needs(tmp_path):
    """research_agent imports research_tests only under __main__; the image must not need it."""
    module = tmp_path / "m.py"
    module.write_text("import os\nif __name__ == '__main__':\n    import research_tests\n", encoding="utf-8")
    (tmp_path / "research_tests.py").write_text("", encoding="utf-8")
    assert local_imports(module, tmp_path) == set()
    module.write_text("import research_tests\n", encoding="utf-8")
    assert local_imports(module, tmp_path) == {"research_tests"}
