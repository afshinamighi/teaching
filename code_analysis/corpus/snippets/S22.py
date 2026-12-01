"""S22 · clinic — export appointment data for an external researcher."""
import csv
import hashlib


class ResearchExport:
    def __init__(self, appointments) -> None:
        self.appointments = appointments  # objects with .patient_email, .date, .department

    def write(self, path: str) -> None:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["patient_key", "date", "department"])
            for a in self.appointments:
                key = hashlib.sha256(a.patient_email.lower().encode()).hexdigest()
                writer.writerow([key, a.date.isoformat(), a.department])
