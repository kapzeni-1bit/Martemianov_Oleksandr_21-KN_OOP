"""Задача 4.9 — гроші (копійки + валюта)."""
from functools import total_ordering
from numbers import Real


@total_ordering
class Money:
    def __init__(self, cents, currency="UAH"):
        if not isinstance(cents, int) or isinstance(cents, bool):
            raise ValueError("Сума в копійках має бути цілою")
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("Валюта має бути непорожнім рядком")
        self.cents = cents
        self.currency = currency.strip().upper()

    def _check(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Різні валюти: {self.currency} і {other.currency}")

    def __str__(self):
        sign = "-" if self.cents < 0 else ""
        units, cents = divmod(abs(self.cents), 100)
        return f"{sign}{units}.{cents:02d} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents}, {self.currency!r})"

    def __add__(self, other):
        if isinstance(other, int) and not isinstance(other, bool) and other == 0:
            return Money(self.cents, self.currency)
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self.cents + other.cents, self.currency)

    def __radd__(self, other):
        # підтримка sum(): початкове значення 0
        if isinstance(other, int) and not isinstance(other, bool) and other == 0:
            return Money(self.cents, self.currency)
        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return Money(self.cents - other.cents, self.currency)

    def __mul__(self, k):
        if isinstance(k, bool) or not isinstance(k, Real):
            return NotImplemented
        return Money(round(self.cents * k), self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents and self.currency == other.currency

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check(other)
        return self.cents < other.cents

    def __hash__(self):
        return hash((self.cents, self.currency))

    def __bool__(self):
        return self.cents != 0


if __name__ == "__main__":
    a, b = Money(1050), Money(250)
    print(a, b, a + b, a - b, a * 2, a > b, bool(Money(0)), sum([a, b, Money(100)]))
    print(repr(a))
