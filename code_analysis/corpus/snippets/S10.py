"""S10 · webshop — apply a percentage discount to a product price."""


class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price

    def discounted_price(self, percent: float) -> float:
        return round(self.price * (1 - percent / 100), 2)
