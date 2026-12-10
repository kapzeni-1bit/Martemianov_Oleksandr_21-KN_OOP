"""Задача 13.10 — команди додавання/видалення (Command) з undo."""

from .editor_history import History
from .editor import Command


class AddToCart(Command):
    def __init__(self, cart, product, qty=1):
        self.cart, self.product, self.qty = cart, product, qty

    def execute(self):
        self.cart.add(self.product, self.qty)

    def undo(self):
        self.cart.remove(self.product.name, self.qty)


class RemoveFromCart(Command):
    def __init__(self, cart, name, qty=None):
        self.cart, self.name, self.qty = cart, name, qty
        self._product = None
        self._removed = 0

    def execute(self):
        self._product = self.cart.get_product(self.name)
        self._removed = self.cart.remove(self.name, self.qty)

    def undo(self):
        self.cart.add(self._product, self._removed)


class ShopHistory(History):
    """Історія команд магазину (повторно використовує History)."""


if __name__ == "__main__":
    print("see shop.py demo")
