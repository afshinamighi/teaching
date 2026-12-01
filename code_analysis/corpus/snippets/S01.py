"""S01 · filetools — read the last N lines of a log file."""


class LogReader:
    def __init__(self, path: str) -> None:
        self.path = path

    def tail(self, n: int = 10) -> list[str]:
        f = open(self.path, encoding="utf-8")
        lines = f.readlines()
        f.close()
        return [line.rstrip("\n") for line in lines[-n:]]
