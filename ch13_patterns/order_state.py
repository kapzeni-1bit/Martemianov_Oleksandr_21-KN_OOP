"""Задача 13.9 — патерн State (стани замовлення)."""

from abc import ABC


class InvalidTransition(Exception):
    """Недопустимий перехід між станами."""


class OrderState(ABC):
    """State: за замовчуванням усі переходи заборонені."""

    name = "?"

    def _deny(self, action):
        raise InvalidTransition(f"cannot {action} from {self.name}")

    def pay(self, order):
        self._deny("pay")

    def ship(self, order):
        self._deny("ship")

    def deliver(self, order):
        self._deny("deliver")

    def cancel(self, order):
        self._deny("cancel")


class NewState(OrderState):
    name = "New"

    def pay(self, order):
        order.set_state(PaidState())

    def cancel(self, order):
        order.set_state(CancelledState())


class PaidState(OrderState):
    name = "Paid"

    def ship(self, order):
        order.set_state(ShippedState())

    def cancel(self, order):
        order.set_state(CancelledState())


class ShippedState(OrderState):
    name = "Shipped"

    def deliver(self, order):
        order.set_state(DeliveredState())


class DeliveredState(OrderState):
    name = "Delivered"


class CancelledState(OrderState):
    name = "Cancelled"


if __name__ == "__main__":
    # у режимі __main__ клас винятку дублюється, тому імпортуємо з пакета
    from .order_context import Order
    from .order_state import InvalidTransition

    o = Order()
    o.pay()
    o.ship()
    try:
        o.cancel()
    except InvalidTransition as e:
        print("error:", e)
    o.deliver()
    print(o.state_name)
