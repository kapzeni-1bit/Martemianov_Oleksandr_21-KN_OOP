"""Задача 12.6 (розширення) — Polymorphism: Group без змін `total`."""

from ch12_grasp.tickets import Ticket, total


class Group(Ticket):
    """Груповий квиток на `size` осіб зі знижкою 10 %.

    Polymorphism: новий тип підключається, `total` не змінюється."""

    def __init__(self, size):
        """Створює груповий квиток; розмір має бути > 0."""
        if size <= 0:
            raise ValueError("size must be > 0")
        self._size = size

    def price(self, base):
        """Повертає ціну групи: size * base * 0.9."""
        return self._size * super().price(base) * 0.9


if __name__ == "__main__":
    print(total([Group(4)], 100))
