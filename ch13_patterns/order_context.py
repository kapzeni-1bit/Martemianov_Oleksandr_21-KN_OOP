"""Задача 13.9 — Context патерна State: замовлення."""

from .order_state import NewState, OrderState


class Order:
    """Context: делегує поведінку поточному стану."""

    def __init__(self):
        self._state: OrderState = NewState()

    def set_state(self, state: OrderState):
        self._state = state

    @property
    def state_name(self):
        return self._state.name

    def pay(self):
        self._state.pay(self)

    def ship(self):
        self._state.ship(self)

    def deliver(self):
        self._state.deliver(self)

    def cancel(self):
        self._state.cancel(self)


if __name__ == "__main__":
    o = Order()
    o.pay()
    print(o.state_name)
