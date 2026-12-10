"""Задача 7.1: абстракція Shape та реалізації Rect, Circle."""
import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Абстрактна фігура: площа й периметр обов'язкові, describe() готовий."""

    @abstractmethod
    def area(self) -> float:
        """Площа фігури."""

    @abstractmethod
    def perimeter(self) -> float:
        """Периметр фігури."""

    def describe(self) -> str:
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


class Rect(Shape):
    """Прямокутник зі сторонами w і h (> 0)."""

    def __init__(self, w: float, h: float):
        if w <= 0 or h <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.w, self.h = w, h

    def area(self) -> float:
        return self.w * self.h

    def perimeter(self) -> float:
        return 2 * (self.w + self.h)


class Circle(Shape):
    """Коло з радіусом r (> 0)."""

    def __init__(self, r: float):
        if r <= 0:
            raise ValueError("Радіус має бути додатним")
        self.r = r

    def area(self) -> float:
        return math.pi * self.r ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.r


if __name__ == "__main__":
    for s in (Rect(3, 4), Circle(2)):
        print(s.describe())
