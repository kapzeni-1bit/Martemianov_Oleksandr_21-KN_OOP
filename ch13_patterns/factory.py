"""Задача 13.2 — патерн Factory (Factory Method з реєстром)."""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Абстракція фігури, від якої залежить клієнтський код."""

    @abstractmethod
    def area(self) -> float:
        """Площа фігури."""


def _positive(*values):
    for v in values:
        if not isinstance(v, (int, float)) or v <= 0:
            raise ValueError("dimensions must be positive numbers")


class Circle(Shape):
    """Коло з радіусом ``r``."""

    def __init__(self, r):
        _positive(r)
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


class Rect(Shape):
    """Прямокутник ``w`` x ``h``."""

    def __init__(self, w, h):
        _positive(w, h)
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Square(Rect):
    """Квадрат зі стороною ``a``."""

    def __init__(self, a):
        super().__init__(a, a)


class ShapeFactory:
    """Factory: створює фігури за назвою виду через реєстр творців.

    Новий вид додається через ``register`` без зміни коду фабрики.
    """

    _registry = {}

    @classmethod
    def register(cls, kind, creator):
        """Зареєструвати творця (виклику) для виду ``kind``."""
        if not callable(creator):
            raise TypeError("creator must be callable")
        cls._registry[kind] = creator

    @classmethod
    def unregister(cls, kind):
        """Видалити вид із реєстру (якщо є)."""
        cls._registry.pop(kind, None)

    @classmethod
    def create(cls, kind, *args) -> Shape:
        """Створити фігуру; невідомий вид → ``ValueError``."""
        try:
            creator = cls._registry[kind]
        except KeyError:
            raise ValueError(f"unknown shape kind: {kind!r}") from None
        return creator(*args)


ShapeFactory.register("circle", Circle)
ShapeFactory.register("rect", Rect)
ShapeFactory.register("square", Square)


if __name__ == "__main__":
    for kind, args in [("circle", (1,)), ("rect", (2, 3)), ("square", (4,))]:
        print(kind, round(ShapeFactory.create(kind, *args).area(), 2))
