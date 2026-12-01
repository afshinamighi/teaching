"""S06 · clinic — read the age field from an intake form."""


class IntakeForm:
    def __init__(self, fields: dict[str, str]) -> None:
        self.fields = fields  # raw text typed in by the receptionist

    def age(self) -> int:
        return int(self.fields["age"].strip())

    def is_minor(self) -> bool:
        return self.age() < 18
