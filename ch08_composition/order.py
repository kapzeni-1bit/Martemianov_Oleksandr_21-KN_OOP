"""Задача 8.5: Order володіє рядками OrderLine."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    name: str
    price: float

    def __post_init__(self):
        if not self.name:
            raise ValueError("name must not be empty")
        if self.price < 0:
            raise ValueError("price must be non-negative")


@dataclass(frozen=True)
class OrderLine:
    """Незмінний рядок замовлення."""
    product: Product
    qty: int

    def subtotal(self):
        return self.product.price * self.qty


class Order:
    """Замовлення. Зв'язок: КОМПОЗИЦІЯ — Order сам створює OrderLine;
    зовні доступний лише кортеж незмінних рядків."""

    def __init__(self):
        self._lines = []

    def add(self, product, qty):
        if not isinstance(product, Product):
            raise TypeError("product must be a Product")
        if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
            raise ValueError("qty must be a positive integer")
        for i, line in enumerate(self._lines):
            if line.product == product:
                self._lines[i] = OrderLine(product, line.qty + qty)
                return
        self._lines.append(OrderLine(product, qty))

    def total(self):
        return sum(line.subtotal() for line in self._lines)

    def lines(self):
        return tuple(self._lines)


if __name__ == "__main__":
    o = Order()
    milk = Product("milk", 30)
    o.add(milk, 2)
    o.add(milk, 1)
    o.add(Product("bread", 20), 1)
    print(o.lines(), o.total())
