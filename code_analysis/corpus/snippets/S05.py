"""S05 · webshop — check how many items are in stock."""


class Inventory:
    def __init__(self) -> None:
        self._stock: dict[str, int] = {}

    def receive(self, sku: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self._stock[sku] = self._stock.get(sku, 0) + quantity

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def is_available(self, sku: str, wanted: int = 1) -> bool:
        return self.available(sku) >= wanted
