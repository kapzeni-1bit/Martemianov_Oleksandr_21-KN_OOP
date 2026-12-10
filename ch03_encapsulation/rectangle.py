"""Задача 3.5: прямокутник із валідованими сторонами."""


class Rectangle:
    """Прямокутник; сторони лише додатні."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self.width = width
        self.height = height

    @staticmethod
    def _check(value, label):
        """Перевіряє, що сторона — додатне число."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{label} має бути числом")
        if value <= 0:
            raise ValueError(f"{label} має бути додатною")
        return value

    @property
    def width(self):
        """Ширина."""
        return self._width

    @width.setter
    def width(self, value):
        """Встановлює ширину (> 0)."""
        self._width = self._check(value, "Ширина")

    @property
    def height(self):
        """Висота."""
        return self._height

    @height.setter
    def height(self, value):
        """Встановлює висоту (> 0)."""
        self._height = self._check(value, "Висота")

    @property
    def area(self):
        """Площа."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Периметр."""
        return 2 * (self._width + self._height)


if __name__ == "__main__":
    r = Rectangle(3, 4)
    print(r.area, r.perimeter)
    r.width = 5
    print(r.area)
    try:
        r.height = -1
    except ValueError as e:
        print("Помилка:", e)
