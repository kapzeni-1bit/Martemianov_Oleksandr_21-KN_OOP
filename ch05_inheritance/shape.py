"""Задача 5.4: Shape -> Rectangle -> Square."""


class Shape:
    """Базова фігура; `area()` визначають нащадки."""

    def area(self):
        raise NotImplementedError("area() не реалізовано")


class Rectangle(Shape):
    """Прямокутник зі сторонами width і height."""

    def __init__(self, width, height):
        for v in (width, height):
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v <= 0:
                raise ValueError("Сторони мають бути додатними числами")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    """Квадрат: конструктор Rectangle з однаковими сторонами."""

    def __init__(self, side):
        super().__init__(side, side)

    @property
    def side(self):
        return self.width


if __name__ == "__main__":
    for s in (Rectangle(3, 4), Square(5)):
        print(type(s).__name__, s.area())
