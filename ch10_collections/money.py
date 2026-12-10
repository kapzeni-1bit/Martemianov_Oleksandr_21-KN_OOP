"""Задача 10.2: незмінний клас Money."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Незмінна сума грошей у вказаній валюті."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Перевіряє коректність суми та валюти."""
        if isinstance(self.amount, bool) or not isinstance(self.amount, (int, float)):
            raise TypeError("amount має бути числом")
        if self.amount < 0:
            raise ValueError("amount не може бути від'ємним")
        if not isinstance(self.currency, str) or not self.currency:
            raise ValueError("currency має бути непорожнім рядком")

    def add(self, other: "Money") -> "Money":
        """Повертає НОВИЙ об'єкт — суму двох значень однієї валюти."""
        if not isinstance(other, Money):
            raise TypeError("очікується Money")
        if other.currency != self.currency:
            raise ValueError("різні валюти")
        return Money(self.amount + other.amount, self.currency)


if __name__ == "__main__":
    a, b = Money(100), Money(50)
    print(a.add(b))
    print({a, Money(100)}, {a: "x"})
    try:
        a.amount = 1
    except Exception as e:
        print(type(e).__name__)
