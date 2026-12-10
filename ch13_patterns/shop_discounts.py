"""Задача 13.10 — знижки (Strategy) та пакування (Decorator)."""

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    """Strategy: обчислює підсумкову суму зі знижкою."""

    @abstractmethod
    def apply(self, total: float) -> float: ...


class NoDiscount(DiscountStrategy):
    def apply(self, total):
        return round(total, 2)


class PercentDiscount(DiscountStrategy):
    def __init__(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be in [0, 100]")
        self.percent = percent

    def apply(self, total):
        return round(total * (1 - self.percent / 100), 2)


class FixedDiscount(DiscountStrategy):
    def __init__(self, amount):
        if amount < 0:
            raise ValueError("amount must be >= 0")
        self.amount = amount

    def apply(self, total):
        return round(max(total - self.amount, 0), 2)


class GiftPackaging(DiscountStrategy):
    """Decorator: додає вартість пакування до будь-якої знижки."""

    def __init__(self, inner: DiscountStrategy, fee=2.0):
        if not isinstance(inner, DiscountStrategy):
            raise TypeError("inner must be a DiscountStrategy")
        if fee < 0:
            raise ValueError("fee must be >= 0")
        self.inner, self.fee = inner, fee

    def apply(self, total):
        return round(self.inner.apply(total) + self.fee, 2)


if __name__ == "__main__":
    print(GiftPackaging(PercentDiscount(10)).apply(100))
