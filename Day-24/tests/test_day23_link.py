"""Day-24 imports resolve to the real sibling Day-23, and Day-23 is never written to."""
import importlib
import os
import subprocess
import sys
from pathlib import Path

import pytest

import api
import day23_link
from tests.conftest import snapshot
from day23_link import DAY23_DIR, DAY23_MODULES, DAY24_DIR
from logging_config import setup_logging

pytestmark = pytest.mark.filterwarnings("ignore")


def clean_env(**extra):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONDONTWRITEBYTECODE", "DAY23_PATH")}
    env.update(extra)
    return env


# ---------- imports resolve to the real sibling folder ----------
@pytest.mark.skipif(os.environ.get("DAY23_PATH"), reason="DAY23_PATH override in use (e.g. inside Docker)")
def test_day23_is_the_sibling_folder_next_to_day24():
    assert DAY23_DIR == (DAY24_DIR.parent / "Day-23").resolve()


@pytest.mark.parametrize("name", DAY23_MODULES)
def test_each_day23_module_is_loaded_from_the_day23_folder(name):
    module = importlib.import_module(name)
    assert Path(module.__file__).resolve().parent == DAY23_DIR


def test_every_day23_name_used_by_the_api_comes_from_day23():
    for function in (api.analyze, api.plan_research, api.critique, api.research,
                     api.write_report, api.build_graph, api.run_and_record):
        origin = Path(function.__code__.co_filename).resolve()
        assert DAY23_DIR in origin.parents, f"{function.__name__} comes from {origin}"


def test_no_day24_module_lives_inside_day23():
    for name in ("api", "config", "observability", "logging_config", "day23_link"):
        assert DAY23_DIR not in Path(importlib.import_module(name).__file__).resolve().parents


def test_day23_is_appended_to_sys_path_so_it_cannot_shadow_day24():
    import sys as _sys
    assert str(DAY23_DIR) in _sys.path


def test_day24_env_is_loaded_before_day23_reads_its_settings():
    source = (DAY24_DIR / "config.py").read_text(encoding="utf-8")
    assert source.index("load_dotenv(") < source.index("from coordinator_agent import")


# ---------- Day-23 is never written to ----------
def test_bytecode_writing_is_disabled():
    assert sys.dont_write_bytecode is True


def test_fresh_interpreter_importing_and_running_everything_leaves_day23_unchanged():
    before = snapshot(DAY23_DIR)
    code = ("import config, api, observability\n"
            "from research_graph import run, build_graph\n"
            "from communication_log import run_and_record\n"
            "final, steps = run_and_record(build_graph({'reviews': ['missing_evidence', 'ok']}), 'q')\n"
            "observability.log_run(final, steps)\n"
            "print('status', final['status'])")
    result = subprocess.run([sys.executable, "-c", code], cwd=DAY24_DIR, env=clean_env(),
                            capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    assert "status approved" in result.stdout
    assert snapshot(DAY23_DIR) == before


def test_bytecode_protection_really_works_and_the_check_can_fail(tmp_path):
    """Positive control on a throw-away copy: without day23_link Python DOES write __pycache__."""
    copy = tmp_path / "Day-23-test-copy"
    copy.mkdir()
    for module in DAY23_MODULES:
        (copy / f"{module}.py").write_text((DAY23_DIR / f"{module}.py").read_text(encoding="utf-8"), encoding="utf-8")

    unprotected = subprocess.run(
        [sys.executable, "-c", f"import sys; sys.path.insert(0, {str(copy)!r}); import research_graph"],
        env=clean_env(), capture_output=True, text=True, timeout=60)
    assert unprotected.returncode == 0, unprotected.stderr
    assert (copy / "__pycache__").exists(), "control failed: Python should write bytecode when unprotected"

    for leftover in (copy / "__pycache__").glob("*"):
        leftover.unlink()
    (copy / "__pycache__").rmdir()
    protected = subprocess.run(
        [sys.executable, "-c", "import config, api"], cwd=DAY24_DIR,
        env=clean_env(DAY23_PATH=str(copy)), capture_output=True, text=True, timeout=60)
    assert protected.returncode == 0, protected.stderr
    assert not (copy / "__pycache__").exists(), "day23_link failed to stop bytecode being written next to Day-23"


def test_logging_refuses_to_write_inside_day23():
    target = DAY23_DIR / "app.log"
    existed = target.exists()
    try:
        logger = setup_logging(log_file=str(target))
        assert len(logger.handlers) == 1            # console only
        assert target.exists() == existed           # nothing created in Day-23
    finally:
        setup_logging()


def test_day23_runs_folder_is_never_used():
    """Day-23's run_research.py saves into Day-23/runs. Day-24 must never import or call it."""
    for path in DAY24_DIR.glob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert "run_research" not in text.replace("run_research(", "") or path.name == "api.py"
        assert "communication_log import save" not in text and ".save(" not in text


# ---------- failure messages ----------
def test_missing_day23_gives_a_clear_error(tmp_path):
    result = subprocess.run([sys.executable, "-c", "import config"], cwd=DAY24_DIR,
                            env=clean_env(DAY23_PATH=str(tmp_path / "nope")), capture_output=True, text=True)
    assert result.returncode != 0 and "Day-23 folder not found" in result.stderr


def test_incomplete_day23_names_the_missing_files(tmp_path):
    (tmp_path / "research_graph.py").write_text("", encoding="utf-8")
    result = subprocess.run([sys.executable, "-c", "import config"], cwd=DAY24_DIR,
                            env=clean_env(DAY23_PATH=str(tmp_path)), capture_output=True, text=True)
    assert result.returncode != 0 and "analyzer_agent.py" in result.stderr


def test_inside_day23_helper():
    assert day23_link.inside_day23(DAY23_DIR / "x.log") and not day23_link.inside_day23(DAY24_DIR / "x.log")
