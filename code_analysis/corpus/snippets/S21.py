"""S21 · clinic — number of patients per diagnosis for the annual report."""
from collections import Counter

MIN_GROUP_SIZE = 5


class DiagnosisReport:
    def __init__(self, patients) -> None:
        self.patients = patients  # objects with .diagnosis

    def counts(self) -> dict[str, int]:
        totals = Counter(p.diagnosis for p in self.patients)
        return {d: n for d, n in totals.items() if n >= MIN_GROUP_SIZE}

    def print_report(self) -> None:
        for diagnosis, n in sorted(self.counts().items()):
            print(f"{diagnosis:<30} {n:>5}")
