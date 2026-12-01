"""S08 · webshop — charge a customer for an order."""
import logging

logger = logging.getLogger(__name__)


class PaymentError(Exception):
    pass


class Checkout:
    def __init__(self, gateway) -> None:
        self.gateway = gateway  # object with .charge(order_id, amount)

    def pay(self, order_id: int, amount: float) -> str:
        try:
            return self.gateway.charge(order_id, amount)
        except PaymentError:
            logger.warning("payment failed for order %s", order_id)
            raise
