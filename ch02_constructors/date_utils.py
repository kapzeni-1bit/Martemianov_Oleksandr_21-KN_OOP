"""Задача 2.3: клас Date."""


class Date:
    """Проста дата: рік, місяць, день."""

    _DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, year, month, day):
        """Створює дату з перевіркою коректності.

        :raises TypeError: якщо аргументи не цілі числа
        :raises ValueError: якщо місяць або день поза допустимими межами
        """
        for v in (year, month, day):
            if isinstance(v, bool) or not isinstance(v, int):
                raise TypeError("year, month, day мають бути цілими")
        if year < 1:
            raise ValueError("рік має бути >= 1")
        if not 1 <= month <= 12:
            raise ValueError("місяць має бути 1..12")
        self.year = year
        self.month = month
        if not 1 <= day <= self.days_in_month():
            raise ValueError("некоректний день для цього місяця")
        self.day = day

    @classmethod
    def from_string(cls, s):
        """Створює дату з рядка «РРРР-ММ-ДД».

        :raises ValueError: якщо формат неправильний
        """
        if not isinstance(s, str):
            raise TypeError("очікується рядок")
        parts = s.split("-")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            raise ValueError(f"Невірний формат дати: {s!r}")
        y, m, d = (int(p) for p in parts)
        return cls(y, m, d)

    @staticmethod
    def is_leap(year):
        """True, якщо рік високосний."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self):
        """Кількість днів у місяці цієї дати."""
        if self.month == 2 and Date.is_leap(self.year):
            return 29
        return Date._DAYS[self.month - 1]

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"


if __name__ == "__main__":
    d1 = Date(2024, 2, 10)
    d2 = Date.from_string("2023-02-15")
    d3 = Date.from_string("2000-12-31")
    for d in (d1, d2, d3):
        print(d, "днів у місяці:", d.days_in_month())
    print("1900 високосний?", Date.is_leap(1900))
