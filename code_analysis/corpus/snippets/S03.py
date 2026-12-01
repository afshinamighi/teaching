"""S03 · webshop — store and look up orders in SQLite."""
import sqlite3


class OrderRepository:
    def __init__(self, db_path: str = "shop.db") -> None:
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS orders "
            "(id INTEGER PRIMARY KEY, customer TEXT, total REAL)"
        )

    def add(self, customer: str, total: float) -> int:
        cur = self.conn.execute(
            "INSERT INTO orders (customer, total) VALUES (?, ?)", (customer, total)
        )
        self.conn.commit()
        return cur.lastrowid

    def find(self, order_id: int):
        return self.conn.execute(
            "SELECT id, customer, total FROM orders WHERE id = ?", (order_id,)
        ).fetchone()
