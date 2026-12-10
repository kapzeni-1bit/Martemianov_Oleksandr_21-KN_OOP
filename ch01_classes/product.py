class Product:
    """Товар: назва, ціна та знижка у відсотках (за замовчуванням 0)."""

    def __init__(self, name: str, price: float, discount: float = 0) -> None:
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.name = name
        self.price = price
        self.discount = 0
        self.set_discount(discount)

    def final_price(self) -> float:
        """Ціна з урахуванням знижки."""
        return self.price * (1 - self.discount / 100)

    def set_discount(self, p: float) -> None:
        """Встановити знижку (0..100)."""
        if not 0 <= p <= 100:
            raise ValueError("Знижка має бути в межах 0..100")
        self.discount = p

    def total(self, qty: int) -> float:
        """Вартість qty одиниць за кінцевою ціною."""
        if qty < 0:
            raise ValueError("Кількість не може бути від'ємною")
        return self.final_price() * qty


if __name__ == "__main__":
    p1, p2 = Product("Хліб", 40), Product("Молоко", 50, 10)
    p1.set_discount(50)
    print(p1.final_price(), p2.final_price(), p2.total(3))
