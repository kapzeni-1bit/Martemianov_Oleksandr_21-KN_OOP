"""Задача 12.9 — Protected Variations (GRASP)."""

from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Стабільний інтерфейс, що ізолює точку змін (джерело курсів)."""

    @abstractmethod
    def rate(self, src, dst):
        """Повертає курс обміну src → dst."""


class FixedRates(RateProvider):
    """Фіксовані курси зі словника {(src, dst): курс}."""

    def __init__(self, table):
        """Копіює таблицю курсів."""
        self._table = dict(table)

    def rate(self, src, dst):
        """Повертає курс; невідомий → ValueError."""
        if src == dst:
            return 1.0
        try:
            return self._table[(src, dst)]
        except KeyError:
            raise ValueError(f"no rate {src}->{dst}") from None


class CachedRates(RateProvider):
    """Обгортка з кешем; рахує звернення до джерела."""

    def __init__(self, source):
        """Приймає будь-який RateProvider."""
        self._source = source
        self._cache = {}
        self._source_calls = 0

    def rate(self, src, dst):
        """Повертає курс з кешу або з джерела."""
        key = (src, dst)
        if key not in self._cache:
            self._source_calls += 1
            self._cache[key] = self._source.rate(src, dst)
        return self._cache[key]

    def source_calls(self):
        """Повертає кількість звернень до джерела."""
        return self._source_calls


class Money:
    """Гроші. Protected Variations: залежить лише від RateProvider."""

    def __init__(self, amount, currency):
        """Створює суму у валюті."""
        self._amount = amount
        self._currency = currency

    def convert(self, to, provider):
        """Повертає нові гроші у валюті `to`."""
        return Money(self._amount * provider.rate(self._currency, to), to)

    def amount(self):
        """Повертає суму."""
        return self._amount

    def currency(self):
        """Повертає валюту."""
        return self._currency


if __name__ == "__main__":
    p = CachedRates(FixedRates({("USD", "UAH"): 40.0}))
    m = Money(10, "USD").convert("UAH", p)
    print(m.amount(), m.currency())
