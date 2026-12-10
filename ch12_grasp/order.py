"""Задача 12.1 — Information Expert (GRASP)."""


class Product:
    """Товар. Information Expert: лише товар знає свою ціну,
    тому вартість `qty` одиниць рахує він сам (без геттера ціни)."""

    def __init__(self, name, price):
        """Створює товар; ціна не може бути від'ємною."""
        if not name:
            raise ValueError("name must not be empty")
        if price < 0:
            raise ValueError("price must be >= 0")
        self._name = name
        self._price = price

    def price_for(self, qty):
        """Повертає вартість `qty` одиниць товару."""
        return self._price * qty


class OrderLine:
    """Рядок замовлення. Information Expert: знає товар і кількість,
    отже саме він відповідає за `subtotal()`."""

    def __init__(self, product, qty):
        """Створює рядок; кількість має бути додатною."""
        if qty <= 0:
            raise ValueError("qty must be > 0")
        self._product = product
        self._qty = qty

    def subtotal(self):
        """Повертає вартість рядка."""
        return self._product.price_for(self._qty)


class Order:
    """Замовлення. Information Expert: володіє рядками та знижкою,
    тому саме воно рахує `total()` — без зовнішнього калькулятора."""

    def __init__(self, discount_pct=0):
        """Створює порожнє замовлення зі знижкою 0..100 %."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("discount_pct must be in 0..100")
        self._discount_pct = discount_pct
        self._lines = []

    def add(self, line):
        """Додає рядок до замовлення."""
        self._lines.append(line)

    def total(self):
        """Повертає суму рядків з урахуванням знижки."""
        raw = sum(line.subtotal() for line in self._lines)
        return raw * (100 - self._discount_pct) / 100


if __name__ == "__main__":
    order = Order(discount_pct=10)
    order.add(OrderLine(Product("Книга", 200), 2))
    order.add(OrderLine(Product("Ручка", 10), 5))
    assert order.total() == 405
    print("Разом:", order.total())
