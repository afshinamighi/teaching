"""S12 · webshop — final price for a loyalty-card member."""


class PriceCalculator:
    LOYALTY_BONUS = 5.00  # euro off for members

    def final_price(self, price: float, percent: float, member: bool) -> float:
        percent = min(max(percent, 0), 100)
        result = price * (1 - percent / 100)
        if member:
            result -= self.LOYALTY_BONUS
        return round(result, 2)
