"""Задача 12.5 — High Cohesion (GRASP).

Колишній клас-звалище `Helper` розбито на три зв'язні класи."""

import re


class Stats:
    """High Cohesion: обчислює статистику чисел."""

    @staticmethod
    def mean(values):
        """Повертає середнє арифметичне."""
        if not values:
            raise ValueError("values must not be empty")
        return sum(values) / len(values)

    @staticmethod
    def median(values):
        """Повертає медіану."""
        if not values:
            raise ValueError("values must not be empty")
        s = sorted(values)
        mid = len(s) // 2
        return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2


class TextTools:
    """High Cohesion: перетворює та аналізує текст."""

    @staticmethod
    def slugify(text):
        """Перетворює текст на slug: малі літери, дефіси."""
        return re.sub(r"[\W_]+", "-", text.lower()).strip("-")

    @staticmethod
    def word_count(text):
        """Повертає кількість слів."""
        return len(text.split())


class Calendar:
    """High Cohesion: відповідає на питання про календар."""

    _DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    @staticmethod
    def is_leap(year):
        """Повертає True для високосного року."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @classmethod
    def days_in_month(cls, year, month):
        """Повертає кількість днів у місяці."""
        if not 1 <= month <= 12:
            raise ValueError("month must be in 1..12")
        if month == 2 and cls.is_leap(year):
            return 29
        return cls._DAYS[month - 1]


if __name__ == "__main__":
    print(Stats.median([3, 1, 2]), TextTools.slugify("Hello, World!"),
          Calendar.days_in_month(2024, 2))
