"""Задача 3.9: коло з кешованою площею."""

import math


class Circle:
    """Коло; площа кешується і перераховується лише після зміни радіуса."""

    def __init__(self, radius):
        """Створює коло."""
        self._area = None
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self):
        """Радіус (> 0)."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Встановлює радіус і скидає кеш площі."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Радіус має бути числом")
        if value <= 0:
            raise ValueError("Радіус має бути додатним")
        self._radius = value
        self._area = None

    @property
    def area(self):
        """Площа (береться з кешу, якщо радіус не змінювався)."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self._compute_count += 1
        return self._area

    @property
    def compute_count(self):
        """Скільки разів площу було реально обчислено."""
        return self._compute_count


if __name__ == "__main__":
    c = Circle(2)
    print(c.area, c.area, c.compute_count)
    c.radius = 3
    print(c.area, c.compute_count)
    try:
        c.radius = 0
    except ValueError as e:
        print("Помилка:", e)
