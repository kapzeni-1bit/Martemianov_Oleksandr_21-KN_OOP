"""Задача 13.10 — товари та ProductFactory (патерн Factory)."""


class Product:
    """Товар із ціною та ставкою ПДВ."""

    VAT = 0.0

    def __init__(self, name, price):
        if not name:
            raise ValueError("name required")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("price must be a non-negative number")
        self.name = name
        self.price = price

    def price_with_vat(self):
        return round(self.price * (1 + self.VAT), 2)


class Book(Product):
    VAT = 0.07


class Electronics(Product):
    VAT = 0.20


class ProductFactory:
    """Factory з реєстром видів товарів (розширюється через register)."""

    _registry = {"book": Book, "electronics": Electronics}

    @classmethod
    def register(cls, kind, creator):
        cls._registry[kind] = creator

    @classmethod
    def create(cls, kind, name, price) -> Product:
        if kind not in cls._registry:
            raise ValueError(f"unknown product kind: {kind!r}")
        return cls._registry[kind](name, price)


if __name__ == "__main__":
    print(ProductFactory.create("book", "Kobzar", 100).price_with_vat())
    print(ProductFactory.create("electronics", "Phone", 100).price_with_vat())
