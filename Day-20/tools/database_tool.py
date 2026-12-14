import sqlite3

from tools.file_reader import DATA_FOLDER

DATABASE = DATA_FOLDER / "company.db"

# The model picks a name from this list. It never writes SQL.
QUERIES = {
    "customer_orders": "SELECT order_id, product, amount FROM orders WHERE customer_id = ? ORDER BY order_id",
    "customer_total": "SELECT COUNT(*) AS orders, SUM(amount) AS total FROM orders WHERE customer_id = ?",
    "top_customers": "SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id ORDER BY total DESC LIMIT 5",
}


def database_tool(operation, customer_id=None):
    if operation not in QUERIES:
        return {"ok": False, "error": "Unknown operation"}

    values = ()
    if operation != "top_customers":
        text = str(customer_id)
        if not (text.isascii() and text.isdigit() and len(text) <= 9):
            return {"ok": False, "error": "customer_id must be a whole number"}
        values = (int(text),)

    if not DATABASE.is_file():
        return {"ok": False, "error": "Database not found. Run setup_db.py first"}

    connection = None
    try:
        # mode=ro opens the database read-only
        connection = sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        rows = [dict(row) for row in connection.execute(QUERIES[operation], values)]
    except sqlite3.Error as error:
        return {"ok": False, "error": f"Database error: {error}"}
    finally:
        if connection:
            connection.close()

    if not rows or rows[0].get("orders") == 0:
        return {"ok": False, "error": "No records found"}
    return {"ok": True, "result": rows}
