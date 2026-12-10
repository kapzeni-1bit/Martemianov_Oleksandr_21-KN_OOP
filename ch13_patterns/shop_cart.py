"""Задача 13.10 — кошик (Observer: слухачі отримують події змін)."""

from .shop_discounts import DiscountStrategy, NoDiscount


class Cart:
    """Subject: кошик; слухачі — функції ``listener(event, name, qty)``."""

    def __init__(self):
        self._items = {}  # name -> [product, qty]
        self._listeners = []

    def subscribe(self, listener):
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener):
        if listener in self._listeners:
            self._listeners.remove(listener)

    def _notify(self, event, name, qty):
        for fn in list(self._listeners):
            fn(event, name, qty)

    def add(self, product, qty=1):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be a positive integer")
        entry = self._items.setdefault(product.name, [product, 0])
        entry[1] += qty
        self._notify("added", product.name, qty)

    def remove(self, name, qty=None):
        """Прибрати ``qty`` (або все); повертає прибрану кількість."""
        if name not in self._items:
            raise KeyError(name)
        have = self._items[name][1]
        if qty is None:
            qty = have
        if not isinstance(qty, int) or not 0 < qty <= have:
            raise ValueError("invalid qty")
        if qty == have:
            del self._items[name]
        else:
            self._items[name][1] -= qty
        self._notify("removed", name, qty)
        return qty

    def get_product(self, name):
        return self._items[name][0]

    def quantity(self, name):
        return self._items[name][1] if name in self._items else 0

    def subtotal(self):
        return round(sum(p.price_with_vat() * q
                         for p, q in self._items.values()), 2)

    def total(self, discount: DiscountStrategy = None):
        return (discount or NoDiscount()).apply(self.subtotal())

    def __len__(self):
        return sum(q for _, q in self._items.values())


if __name__ == "__main__":
    from .shop_products import ProductFactory

    c = Cart()
    c.subscribe(lambda *e: print("event:", e))
    c.add(ProductFactory.create("book", "Kobzar", 100), 2)
    print(c.total())
