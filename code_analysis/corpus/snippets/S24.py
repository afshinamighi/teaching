"""S24 · clinic — book an appointment slot for a patient."""


class Patient:
    def __init__(self, patient_id: int, name: str, birth_date: str, phone: str) -> None:
        self.patient_id = patient_id
        self.name = name
        self.birth_date = birth_date
        self.phone = phone

    def __repr__(self) -> str:
        return f"Patient({self.patient_id}, {self.name}, {self.birth_date}, {self.phone})"


class Scheduler:
    def __init__(self) -> None:
        self.slots: dict[str, Patient] = {}

    def book(self, slot: str, patient: Patient) -> None:
        if slot in self.slots:
            raise ValueError(f"slot {slot} already taken, cannot book {patient!r}")
        self.slots[slot] = patient
