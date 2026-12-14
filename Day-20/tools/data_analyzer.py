import csv
import math

from tools.file_reader import DATA_FOLDER


def _number(text):
    try:
        value = float((text or "").replace(",", "").strip())
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def data_analyzer(file_name, operation, column=None, group_by=None):
    path = (DATA_FOLDER / str(file_name)).resolve()
    if not path.is_relative_to(DATA_FOLDER) or path.suffix.lower() != ".csv":
        return {"ok": False, "error": "Only CSV files in the data folder are allowed"}
    if not path.is_file():
        return {"ok": False, "error": "File not found"}
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            header = file.readline()
            file.seek(0)
            # Accept tab-separated files as well as comma-separated ones
            delimiter = "\t" if "\t" in header else ","
            reader = csv.DictReader(file, delimiter=delimiter)
            columns = reader.fieldnames or []
            rows = list(reader)
    except (OSError, UnicodeDecodeError, csv.Error):
        return {"ok": False, "error": "Could not read the CSV file"}
    if not rows:
        return {"ok": False, "error": "The file has no data rows"}

    if operation == "describe":
        missing = {c: sum(not (r[c] or "").strip() for r in rows) for c in columns}
        return {"ok": True, "result": {"rows": len(rows), "columns": columns, "missing": missing}}

    if operation not in ("sum", "average", "min", "max", "group_sum"):
        return {"ok": False, "error": "Unknown operation"}
    # Accept Revenue for revenue
    names = {name.lower(): name for name in columns}
    column = names.get(str(column).lower())
    if column is None:
        return {"ok": False, "error": f"'column' (the number column) is missing or wrong. Available: {columns}"}
    if operation == "group_sum":
        group_by = names.get(str(group_by).lower())
        if group_by is None:
            return {"ok": False, "error": f"'group_by' is missing or wrong. Available: {columns}"}

    pairs = [(row, _number(row[column])) for row in rows]
    valid = [(row, value) for row, value in pairs if value is not None]
    if not valid:
        return {"ok": False, "error": f"No numbers in column '{column}'"}
    values = [value for _, value in valid]

    if operation == "group_sum":
        totals = {}
        for row, value in valid:
            key = (row[group_by] or "").strip() or "(blank)"
            totals[key] = totals.get(key, 0) + value
        ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
        answer = dict(ranked[:20])
    elif operation == "sum":
        answer = sum(values)
    elif operation == "average":
        answer = round(sum(values) / len(values), 2)
    else:
        answer = min(values) if operation == "min" else max(values)

    return {"ok": True, "result": answer, "rows_used": len(valid),
            "rows_skipped": len(rows) - len(valid)}
