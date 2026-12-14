import sqlite3
from pathlib import Path

Path("data").mkdir(exist_ok=True)
connection = sqlite3.connect("data/company.db")
connection.executescript("""
DROP TABLE IF EXISTS orders;
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL
);
INSERT INTO orders VALUES
    (1, 101, 'Laptop', 60000),
    (2, 102, 'Mouse', 800),
    (3, 102, 'Keyboard', 1500),
    (4, 103, 'Monitor', 12000);
""")
connection.commit()
connection.close()
print("Database created: data/company.db")
