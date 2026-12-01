"""S11 · webshop — subtract a gift voucher from a basket total."""


class Basket:
    def __init__(self) -> None:
        self.items: list[tuple[str, float]] = []

    def add(self, name: str, price: float) -> None:
        if price < 0:
            raise ValueError("price cannot be negative")
        self.items.append((name, price))

    def total(self) -> float:
        return sum(price for _, price in self.items)

    def total_after_voucher(self, voucher: float) -> float:
        return max(self.total() - voucher, 0.0)
