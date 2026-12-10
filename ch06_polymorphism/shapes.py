"""Задача 6.1: геометричні фігури та поліморфні функції над ними."""
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Абстрактна фігура зі спільним інтерфейсом area() / perimeter()."""

    @abstractmethod
    def area(self) -> float:
        """Повертає площу фігури."""

    @abstractmethod
    def perimeter(self) -> float:
        """Повертає периметр фігури."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(area={self.area():.2f})"


class Circle(Shape):
    """Коло з радіусом r > 0."""

    def __init__(self, r: float):
        if r <= 0:
            raise ValueError("Радіус має бути додатним")
        self.r = r

    def area(self) -> float:
        """Площа кола."""
        return math.pi * self.r ** 2

    def perimeter(self) -> float:
        """Довжина кола."""
        return 2 * math.pi * self.r


class Rectangle(Shape):
    """Прямокутник зі сторонами w і h > 0."""

    def __init__(self, w: float, h: float):
        if w <= 0 or h <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.w, self.h = w, h

    def area(self) -> float:
        """Площа прямокутника."""
        return self.w * self.h

    def perimeter(self) -> float:
        """Периметр прямокутника."""
        return 2 * (self.w + self.h)


class Triangle(Shape):
    """Трикутник за трьома сторонами (перевіряється нерівність трикутника)."""

    def __init__(self, a: float, b: float, c: float):
        if min(a, b, c) <= 0:
            raise ValueError("Сторони мають бути додатними")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Трикутник з такими сторонами не існує")
        self.a, self.b, self.c = a, b, c

    def area(self) -> float:
        """Площа за формулою Герона."""
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def perimeter(self) -> float:
        """Периметр трикутника."""
        return self.a + self.b + self.c


def total_area(shapes) -> float:
    """Сумарна площа всіх фігур (0 для порожнього списку)."""
    return sum(s.area() for s in shapes)


def largest(shapes) -> Shape:
    """Фігура з найбільшою площею; ValueError для порожнього списку."""
    shapes = list(shapes)
    if not shapes:
        raise ValueError("Список фігур порожній")
    return max(shapes, key=lambda s: s.area())


def sort_by_area(shapes, reverse: bool = False) -> list:
    """Повертає новий список фігур, відсортований за площею."""
    return sorted(shapes, key=lambda s: s.area(), reverse=reverse)


if __name__ == "__main__":
    items = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    print("Сума площ:", round(total_area(items), 2))
    print("Найбільша:", largest(items))
    print("За площею:", sort_by_area(items))
