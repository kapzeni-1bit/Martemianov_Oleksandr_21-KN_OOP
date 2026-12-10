"""Задача 6.4: платіжні методи з різними комісіями."""
from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Платіжний метод; pay(amount) -> (списано, комісія)."""

    @abstractmethod
    def fee(self, amount: float) -> float:
        """Комісія для суми amount."""

    def pay(self, amount: float) -> tuple:
        """Повертає (списано всього, комісія)."""
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        fee = round(self.fee(amount), 2)
        return round(amount + fee, 2), fee


class Card(PaymentMethod):
    """Картка: 1.5 %."""

    def fee(self, amount):
        return amount * 0.015


class PayPal(PaymentMethod):
    """PayPal: 3 % + 5 грн."""

    def fee(self, amount):
        return amount * 0.03 + 5


class Crypto(PaymentMethod):
    """Криптовалюта: 0.5 %."""

    def fee(self, amount):
        return amount * 0.005


def cheapest(methods, amount: float) -> PaymentMethod:
    """Метод з найменшою комісією для заданої суми."""
    methods = list(methods)
    if not methods:
        raise ValueError("Список методів порожній")
    return min(methods, key=lambda m: m.pay(amount)[1])


if __name__ == "__main__":
    ms = [Card(), PayPal(), Crypto()]
    for m in ms:
        print(type(m).__name__, m.pay(1000))
    print("Найдешевший:", type(cheapest(ms, 1000)).__name__)
