"""Data Analyzer tool: basic statistics for CSV files in the data folder."""
import csv
import math

from tools.file_reader import DATA_FOLDER

NUMBER_OPERATIONS = ("sum", "average", "min", "max", "group_sum")
MAX_GROUPS = 20  # keeps the reply sent to the model small
NOISE_DECIMALS = 10  # turns 0.30000000000000004 into 0.3


class AnalyzerError(Exception):
    """An expected problem, with a message that is safe to show the user."""


def _error(message):
    return {"ok": False, "error": message}


def _read_csv(file_name):
    """Return (columns, rows). Raise AnalyzerError if that is not possible."""
    path = (DATA_FOLDER / str(file_name)).resolve()
    if not path.is_relative_to(DATA_FOLDER) or path.suffix.lower() != ".csv":
        raise AnalyzerError("Only CSV files in the data folder are allowed")
    if not path.is_file():
        raise AnalyzerError("File not found")
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            header = file.readline()
            file.seek(0)
            # Accept tab-separated files as well as comma-separated ones
            delimiter = "\t" if "\t" in header else ","
            reader = csv.DictReader(file, delimiter=delimiter)
            columns = reader.fieldnames or []
            rows = list(reader)
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        raise AnalyzerError("Could not read the CSV file") from error
    if not rows:
        raise AnalyzerError("The file has no data rows")
    return columns, rows


def _to_number(text):
    """Convert cell text such as '1,200' to a number, or None if it is not one."""
    try:
        number = float((text or "").replace(",", "").strip())
    except ValueError:
        return None
    return number if math.isfinite(number) else None


def _find_column(columns, requested, argument_name):
    """Match a column name ignoring case. Raise AnalyzerError if there is none."""
    by_lowercase_name = {name.lower(): name for name in columns}
    match = by_lowercase_name.get(str(requested).lower())
    if match is None:
        raise AnalyzerError(f"{argument_name} is missing or wrong. Available: {columns}")
    return match


def _describe(columns, rows):
    """Report the row count, column names and empty cells per column."""
    missing_counts = {
        column: sum(not (row[column] or "").strip() for row in rows)
        for column in columns
    }
    return {"ok": True, "result": {
        "rows": len(rows), "columns": columns, "missing": missing_counts}}


def _group_sum(numbered_rows, group_column):
    """Total the numbers per group, largest first, limited to MAX_GROUPS."""
    totals = {}
    for row, number in numbered_rows:
        group = (row[group_column] or "").strip() or "(blank)"
        totals[group] = totals.get(group, 0) + number
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    top_groups = {group: round(total, NOISE_DECIMALS)
                  for group, total in ranked[:MAX_GROUPS]}
    return {"result": top_groups,
            "total_groups": len(totals),
            "truncated": len(totals) > MAX_GROUPS}


def _summarise(numbers, operation):
    """Calculate sum, average, min or max of a non-empty list."""
    if operation == "sum":
        return round(sum(numbers), NOISE_DECIMALS)
    if operation == "average":
        return round(sum(numbers) / len(numbers), 2)
    return min(numbers) if operation == "min" else max(numbers)


def data_analyzer(file_name, operation, column=None, group_by=None):
    """Analyse a CSV file in the data folder.

    operation is describe, sum, average, min, max or group_sum. All except
    describe need a number column; group_sum also needs group_by.
    Returns {"ok": True, "result": ...} or {"ok": False, "error": ...}.
    """
    try:
        columns, rows = _read_csv(file_name)
        if operation == "describe":
            return _describe(columns, rows)
        if operation not in NUMBER_OPERATIONS:
            return _error("Unknown operation")

        number_column = _find_column(columns, column, "'column' (the number column)")
        group_column = None
        if operation == "group_sum":
            group_column = _find_column(columns, group_by, "'group_by'")
    except AnalyzerError as error:
        return _error(str(error))
    except ValueError:  # unexpected, so do not expose Python's own message
        return _error("Could not analyse the file")

    parsed_rows = [(row, _to_number(row[number_column])) for row in rows]
    numbered_rows = [(row, number) for row, number in parsed_rows if number is not None]
    if not numbered_rows:
        return _error(f"No numbers in column '{number_column}'")

    if operation == "group_sum":
        outcome = _group_sum(numbered_rows, group_column)
    else:
        outcome = {"result": _summarise([n for _, n in numbered_rows], operation)}

    return {"ok": True, **outcome,
            "rows_used": len(numbered_rows),
            "rows_skipped": len(rows) - len(numbered_rows)}
