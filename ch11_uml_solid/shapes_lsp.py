"""Задача 11.6 (L): підстановка Лісков.

Проблема: Square(Rectangle) з зв'язаними width/height ламає stretch().
Рішення: незмінні (frozen) об'єкти; Square — не підклас Rectangle,
обидва реалізують спільну абстракцію Shape.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, replace


# ---- «Поганий» дизайн (для демонстрації помилки) ----
class BadRectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height


class BadSquare(BadRectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def __setattr__(self, name, value):
        if name in ("width", "height"):
            object.__setattr__(self, "width", value)
            object.__setattr__(self, "height", value)
        else:
            object.__setattr__(self, name, value)


def bad_stretch(rect):
    rect.width = 5
    rect.height = 4
    return rect.area()  # очікує 20


# ---- Правильний дизайн ----
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...


def _check_positive(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")
    if value <= 0:
        raise ValueError(f"{name} має бути додатним")


@dataclass(frozen=True)
class Rectangle(Shape):
    width: float
    height: float

    def __post_init__(self):
        _check_positive(self.width, "width")
        _check_positive(self.height, "height")

    def area(self) -> float:
        return self.width * self.height

    def with_width(self, width: float) -> "Rectangle":
        return replace(self, width=width)

    def with_height(self, height: float) -> "Rectangle":
        return replace(self, height=height)


@dataclass(frozen=True)
class Square(Shape):
    side: float

    def __post_init__(self):
        _check_positive(self.side, "side")

    def area(self) -> float:
        return self.side * self.side

    def with_side(self, side: float) -> "Square":
        return replace(self, side=side)


def stretch(rect: Rectangle) -> Rectangle:
    """Ширина 5, висота 4 -> площа завжди 20."""
    return rect.with_width(5).with_height(4)


def total_area(shapes) -> float:
    """Працює з будь-якими Shape — підстановка коректна."""
    return sum(s.area() for s in shapes)


if __name__ == "__main__":
    print("BadSquare:", bad_stretch(BadSquare(3)), "(очікували 20)")
    print("Rectangle:", stretch(Rectangle(1, 1)).area())
    print("Сума площ:", total_area([Rectangle(2, 3), Square(2)]))
