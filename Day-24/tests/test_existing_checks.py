"""Regression: Day-23's original offline checks must keep passing, unchanged."""
import importlib

import pytest


@pytest.mark.parametrize("module", [
    "coordinator_agent", "analyzer_agent", "critic_agent", "writer_agent", "communication_log",
])
def test_original_offline_checks(module, capsys):
    importlib.import_module(module).offline_checks()
    assert "[PASS]" in capsys.readouterr().out


def test_original_graph_route_tests(capsys):
    importlib.import_module("research_graph").run_tests()
    assert capsys.readouterr().out.count("[PASS]") >= 13


def test_original_research_checks(capsys):
    importlib.import_module("research_tests").run()
    assert capsys.readouterr().out.count("[PASS]") >= 11
