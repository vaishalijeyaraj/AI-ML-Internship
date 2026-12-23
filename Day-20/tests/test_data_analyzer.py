"""Checks the Data Analyzer. Run from Day-20: python -m tests.test_data_analyzer"""
from unittest.mock import patch

from tools.data_analyzer import data_analyzer
from tools.file_reader import DATA_FOLDER


def check_sample_file():
    description = data_analyzer("sales.csv", "describe")["result"]
    assert description["rows"] == 6
    assert description["missing"]["revenue"] == 1

    total = data_analyzer("sales.csv", "sum", "Revenue")
    assert total == {"ok": True, "result": 250000.0, "rows_used": 5, "rows_skipped": 1}
    assert data_analyzer("sales.csv", "average", "revenue")["result"] == 50000.0
    assert data_analyzer("sales.csv", "min", "revenue")["result"] == 8000.0
    assert data_analyzer("sales.csv", "max", "revenue")["result"] == 120000.0

    groups = data_analyzer("sales.csv", "group_sum", "revenue", "product")
    assert groups["result"] == {"Laptop": 215000.0, "Mouse": 20000.0, "Keyboard": 15000.0}
    assert groups["total_groups"] == 3 and groups["truncated"] is False


def check_errors():
    for arguments in [
        ("sales.csv", "sum", "profit"),
        ("sales.csv", "group_sum", "revenue", "region"),
        ("sales.csv", "median", "revenue"),
        ("missing.csv", "sum", "revenue"),
        ("../main.py", "describe"),
        ("sales.csv", "sum", "product"),
    ]:
        reply = data_analyzer(*arguments)
        assert reply["ok"] is False and reply["error"], arguments


def check_fixes():
    groups_file = DATA_FOLDER / "_test_groups.csv"
    decimals_file = DATA_FOLDER / "_test_decimals.csv"
    try:
        lines = "".join(f"p{i},{i}\n" for i in range(1, 26))
        groups_file.write_text("product,revenue\n" + lines, encoding="utf-8")
        decimals_file.write_text("product,revenue\na,0.1\na,0.2\n", encoding="utf-8")

        reply = data_analyzer(groups_file.name, "group_sum", "revenue", "product")
        assert len(reply["result"]) == 20
        assert reply["total_groups"] == 25 and reply["truncated"] is True

        assert data_analyzer(decimals_file.name, "sum", "revenue")["result"] == 0.3
        grouped = data_analyzer(decimals_file.name, "group_sum", "revenue", "product")
        assert grouped["result"] == {"a": 0.3}
    finally:
        groups_file.unlink(missing_ok=True)
        decimals_file.unlink(missing_ok=True)


def check_unexpected_error_is_hidden():
    failure = ValueError("internal detail")
    with patch("tools.data_analyzer._read_csv", side_effect=failure):
        reply = data_analyzer("sales.csv", "describe")
    assert reply == {"ok": False, "error": "Could not analyse the file"}


check_sample_file()
check_errors()
check_unexpected_error_is_hidden()
check_fixes()
print("All data analyzer checks passed")
