"""Day-24 must REUSE Day-23, never copy it. The detector itself is proven first."""
import inspect
import textwrap

import pytest

import research_graph
from day23_link import DAY23_DIR, DAY24_DIR
from tests.duplication import find_duplicates


# ---------- the real check ----------
def test_day24_contains_no_copy_of_any_day23_source():
    findings = find_duplicates(DAY23_DIR, DAY24_DIR)
    assert findings == [], "Day-24 duplicates Day-23 code:\n" + "\n".join(findings)


def test_day24_has_no_file_named_like_a_day23_module():
    day23 = {p.name for p in DAY23_DIR.glob("*.py")}
    day24 = {p.name for p in DAY24_DIR.glob("*.py")}
    assert not (day23 & day24), f"name clash (a Day-24 file would shadow Day-23): {day23 & day24}"


# ---------- proof that the detector catches real copies ----------
@pytest.fixture
def folders(tmp_path):
    source, candidate = tmp_path / "source", tmp_path / "candidate"
    source.mkdir(), candidate.mkdir()
    (source / "research_graph.py").write_text(inspect.getsource(research_graph), encoding="utf-8")
    return source, candidate


def test_detector_flags_a_copied_file(folders):
    source, candidate = folders
    (candidate / "my_graph.py").write_text((source / "research_graph.py").read_text(encoding="utf-8"), encoding="utf-8")
    assert any("identical content" in f for f in find_duplicates(source, candidate))


def test_detector_flags_the_same_file_name(folders):
    source, candidate = folders
    (candidate / "research_graph.py").write_text("x = 1\n", encoding="utf-8")
    assert any("same file name" in f for f in find_duplicates(source, candidate))


def test_detector_flags_a_pasted_function(folders):
    source, candidate = folders
    (candidate / "helpers.py").write_text(inspect.getsource(research_graph.coordinator), encoding="utf-8")
    assert any("coordinator" in f and "copied" in f for f in find_duplicates(source, candidate))


def test_detector_flags_a_renamed_copy_of_a_function(folders):
    source, candidate = folders
    renamed = inspect.getsource(research_graph.guarded).replace("def guarded(", "def protect(")
    (candidate / "helpers.py").write_text(renamed, encoding="utf-8")
    assert any("renamed" in f for f in find_duplicates(source, candidate))


def test_detector_flags_a_pasted_block_of_lines(folders):
    source, candidate = folders
    block = "\n".join(inspect.getsource(research_graph.coordinator).splitlines()[8:20])
    (candidate / "snippet.py").write_text("def other():\n" + textwrap.indent(textwrap.dedent(block), "    ") + "\n",
                                          encoding="utf-8")
    assert any("identical consecutive code lines" in f for f in find_duplicates(source, candidate))


# ---------- proof that legitimate reuse is NOT flagged ----------
def test_detector_ignores_imports_and_calls_to_day23(folders):
    source, candidate = folders
    (candidate / "service.py").write_text(textwrap.dedent('''
        import sys
        from research_graph import build_graph, initial_state, decide_verdict, supported_claims
        from analyzer_agent import analyze
        from critic_agent import critique

        def run(question):
            graph = build_graph({"research": lambda state: {}})
            return graph.invoke(initial_state(question), {"recursion_limit": 40})

        def verdict(claims, scores):
            return decide_verdict(claims, scores, [], "weak_analysis")
    '''), encoding="utf-8")
    assert find_duplicates(source, candidate) == []


def test_detector_ignores_a_reference_to_the_day23_path(folders):
    source, candidate = folders
    (candidate / "link.py").write_text(
        'import sys\nfrom pathlib import Path\nsys.path.append(str(Path(__file__).parent.parent / "Day-23"))\n',
        encoding="utf-8")
    assert find_duplicates(source, candidate) == []
