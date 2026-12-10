"""Задача 7.4: Vehicle з абстрактною властивістю max_speed."""
from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Транспортний засіб; max_speed (км/год) задають нащадки."""

    @property
    @abstractmethod
    def max_speed(self) -> float:
        """Максимальна швидкість, км/год."""

    def travel_time(self, km: float) -> float:
        """Час у дорозі в годинах."""
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        return km / self.max_speed


class Car(Vehicle):
    """Автомобіль."""

    @property
    def max_speed(self) -> float:
        return 120


class Bicycle(Vehicle):
    """Велосипед."""

    @property
    def max_speed(self) -> float:
        return 25


class Plane(Vehicle):
    """Літак."""

    @property
    def max_speed(self) -> float:
        return 900


if __name__ == "__main__":
    for v in (Car(), Bicycle(), Plane()):
        print(type(v).__name__, v.max_speed, round(v.travel_time(300), 2))
