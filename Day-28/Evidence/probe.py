"""Records how data_analyzer handles edge cases. Run from the Day-20 folder."""
import os
import sys
from pathlib import Path

sys.path.insert(0, os.getcwd())
from tools.data_analyzer import data_analyzer  # noqa: E402

groups = Path("data/_probe_groups.csv")
decimals = Path("data/_probe_decimals.csv")
try:
    rows = "".join(f"p{i},{i}\n" for i in range(1, 26))
    groups.write_text("product,revenue\n" + rows, encoding="utf-8")
    decimals.write_text("product,revenue\na,0.1\nb,0.2\n", encoding="utf-8")

    result = data_analyzer(groups.name, "group_sum", "revenue", "product")
    print("1. Groups in file: 25, groups returned:", len(result["result"]))
    print("   Keys in reply:", list(result))

    result = data_analyzer(decimals.name, "sum", "revenue")
    print("2. Sum of 0.1 and 0.2:", result["result"])

    try:
        print("3. Null character in name:", data_analyzer("a\0.csv", "describe"))
    except Exception as error:
        print("3. Null character in name raised:", type(error).__name__, error)
finally:
    groups.unlink(missing_ok=True)
    decimals.unlink(missing_ok=True)
