"""S15 · webshop — create a demo account for trying out the shop."""
import hashlib

DEMO_PASSWORD = "demo1234"


class UserAccounts:
    def __init__(self) -> None:
        self.users: dict[str, str] = {}

    def register(self, username: str, password: str) -> None:
        digest = hashlib.sha256(password.encode()).hexdigest()
        self.users[username] = digest

    def create_demo_user(self) -> str:
        self.register("demo", DEMO_PASSWORD)
        return "demo"
