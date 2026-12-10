"""Задача 11.5 (O): ціна зі знижкою через стратегії замість if/elif."""
from abc import ABC, abstractmethod


def price_legacy(kind: str, amount: float) -> float:
    """«Поганий» код: кожен новий тип клієнта = правка цієї функції."""
    if kind == "regular":
        return amount
    elif kind == "vip":
        return amount * 0.8
    elif kind == "student":
        return amount * 0.9
    raise ValueError(f"Невідомий тип клієнта: {kind}")


class Discount(ABC):
    @abstractmethod
    def apply(self, amount: float) -> float: ...


class RegularDiscount(Discount):
    def apply(self, amount: float) -> float:
        return amount


class VipDiscount(Discount):
    def apply(self, amount: float) -> float:
        return amount * 0.8


class StudentDiscount(Discount):
    def apply(self, amount: float) -> float:
        return amount * 0.9


class DiscountRegistry:
    """Реєстр стратегій: розширюється через register, без правок коду."""

    def __init__(self):
        self._discounts: dict[str, Discount] = {}

    def register(self, kind: str, discount: Discount) -> None:
        if not isinstance(discount, Discount):
            raise TypeError("Очікується Discount")
        self._discounts[kind] = discount

    def get(self, kind: str) -> Discount:
        try:
            return self._discounts[kind]
        except KeyError:
            raise ValueError(f"Невідомий тип клієнта: {kind}") from None


def default_registry() -> DiscountRegistry:
    reg = DiscountRegistry()
    reg.register("regular", RegularDiscount())
    reg.register("vip", VipDiscount())
    reg.register("student", StudentDiscount())
    return reg


DEFAULT_REGISTRY = default_registry()


def price(kind: str, amount: float, registry: DiscountRegistry = DEFAULT_REGISTRY) -> float:
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("amount має бути числом")
    if amount < 0:
        raise ValueError("amount не може бути від'ємним")
    return registry.get(kind).apply(amount)


if __name__ == "__main__":
    for k in ("regular", "vip", "student"):
        print(k, price(k, 100), price_legacy(k, 100))
