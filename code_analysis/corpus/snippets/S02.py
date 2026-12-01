"""S02 · library — export the catalogue to a CSV file."""
import csv


class CatalogExporter:
    def __init__(self, books) -> None:
        self.books = books  # list of Book objects with .isbn, .title, .author

    def to_csv(self, path: str) -> int:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["isbn", "title", "author"])
            for book in self.books:
                writer.writerow([book.isbn, book.title, book.author])
        return len(self.books)
