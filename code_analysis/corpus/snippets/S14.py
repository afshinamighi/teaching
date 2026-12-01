"""S14 · library — look up a book cover via an online service."""
import os
import urllib.parse
import urllib.request


class CoverService:
    BASE_URL = "https://covers.example.org/api/v1/cover"

    def __init__(self) -> None:
        self.token = os.environ["COVER_API_TOKEN"]

    def cover_url(self, isbn: str) -> str:
        query = urllib.parse.urlencode({"isbn": isbn})
        request = urllib.request.Request(
            f"{self.BASE_URL}?{query}",
            headers={"Authorization": f"Bearer {self.token}"},
        )
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.read().decode("utf-8")
