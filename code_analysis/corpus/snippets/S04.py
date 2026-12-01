"""S04 · library — average star rating of a book."""


class Book:
    def __init__(self, isbn: str, title: str) -> None:
        self.isbn = isbn
        self.title = title
        self.ratings: list[int] = []

    def add_rating(self, stars: int) -> None:
        if not 1 <= stars <= 5:
            raise ValueError("stars must be between 1 and 5")
        self.ratings.append(stars)

    def average_rating(self) -> float:
        return sum(self.ratings) / len(self.ratings)
