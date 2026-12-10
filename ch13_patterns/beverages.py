"""Задача 13.5 — патерн Decorator."""

from abc import ABC, abstractmethod


class Beverage(ABC):
    """Компонент: напій."""

    @abstractmethod
    def description(self) -> str: ...

    @abstractmethod
    def cost(self) -> float: ...


class Espresso(Beverage):
    def description(self):
        return "Espresso"

    def cost(self):
        return 2.0


class Tea(Beverage):
    def description(self):
        return "Tea"

    def cost(self):
        return 1.5


class AddOn(Beverage):
    """Базовий Decorator: огортає напій і додає ціну/опис."""

    NAME = ""
    PRICE = 0.0

    def __init__(self, beverage: Beverage):
        if not isinstance(beverage, Beverage):
            raise TypeError("beverage must be a Beverage")
        self._beverage = beverage

    def description(self):
        return f"{self._beverage.description()}, {self.NAME}"

    def cost(self):
        return round(self._beverage.cost() + self.PRICE, 2)


class Milk(AddOn):
    NAME, PRICE = "Milk", 0.5


class Sugar(AddOn):
    NAME, PRICE = "Sugar", 0.2


class Caramel(AddOn):
    NAME, PRICE = "Caramel", 0.7


if __name__ == "__main__":
    drink = Sugar(Sugar(Milk(Espresso())))
    print(drink.description(), drink.cost())
