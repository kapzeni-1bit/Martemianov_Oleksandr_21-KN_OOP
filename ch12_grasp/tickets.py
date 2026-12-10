"""Задача 12.6 — Polymorphism (GRASP)."""


class Ticket:
    """Базовий квиток. Polymorphism: кожен тип сам знає свою ціну,
    тому виклик не розгалужується через `if` за типом."""

    factor = 1.0

    def price(self, base):
        """Повертає ціну квитка від базової ціни."""
        if base < 0:
            raise ValueError("base must be >= 0")
        return base * self.factor


class Adult(Ticket):
    """Дорослий: повна ціна."""

    factor = 1.0


class Child(Ticket):
    """Дитячий: 50 % ціни."""

    factor = 0.5


class Senior(Ticket):
    """Пенсійний: 70 % ціни."""

    factor = 0.7


def total(tickets, base):
    """Повертає суму цін квитків без перевірки типів."""
    return sum(t.price(base) for t in tickets)


if __name__ == "__main__":
    print(total([Adult(), Child(), Senior()], 100))
