"""S23 · clinic — print the daily ward list for the cleaning staff."""


class WardList:
    def __init__(self, patients) -> None:
        self.patients = patients  # objects with .room, .infection_status

    def print_for_cleaning(self) -> None:
        for p in sorted(self.patients, key=lambda p: p.room):
            if p.infection_status == "positive":
                print(f"Room {p.room}: use protocol B")
            else:
                print(f"Room {p.room}: standard cleaning")
