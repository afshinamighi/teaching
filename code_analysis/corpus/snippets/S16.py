"""S16 · library — search books by title."""
import sqlite3


class BookSearch:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    def by_title(self, term: str) -> list[tuple]:
        with sqlite3.connect(self.db_path) as conn:
            query = f"SELECT isbn, title FROM books WHERE title LIKE '%{term}%'"
            return conn.execute(query).fetchall()
