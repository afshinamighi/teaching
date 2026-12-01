"""S17 · library — search books by author."""
import sqlite3


class AuthorSearch:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    def by_author(self, name: str) -> list[tuple]:
        conn = sqlite3.connect(self.db_path)
        try:
            return conn.execute(
                "SELECT isbn, title FROM books WHERE author LIKE ?", (f"%{name}%",)
            ).fetchall()
        finally:
            conn.close()
