"""Задача 2.7: клас Money."""

from decimal import Decimal, InvalidOperation


class Money:
    """Грошова сума, що зберігається в копійках (ціле число)."""

    def __init__(self, kopecks=0):
        """Створює суму в копійках.

        :raises TypeError: якщо kopecks не ціле
        :raises ValueError: якщо kopecks від'ємне
        """
        if isinstance(kopecks, bool) or not isinstance(kopecks, int):
            raise TypeError("kopecks має бути цілим числом")
        if kopecks < 0:
            raise ValueError("сума не може бути від'ємною")
        self.kopecks = kopecks

    @classmethod
    def from_float(cls, x):
        """Створює суму з гривень (float/int), округлення до копійки."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("x має бути числом")
        return cls(int((Decimal(str(x)) * 100).to_integral_value()))

    @classmethod
    def from_string(cls, s):
        """Створює суму з рядка на кшталт «12.50».

        :raises ValueError: якщо рядок не є числом
        """
        if not isinstance(s, str):
            raise TypeError("очікується рядок")
        try:
            value = Decimal(s.strip())
        except InvalidOperation:
            raise ValueError(f"Невірний формат суми: {s!r}") from None
        if not value.is_finite():
            raise ValueError(f"Невірний формат суми: {s!r}")
        return cls(int((value * 100).to_integral_value()))

    def to_float(self):
        """Сума в гривнях як float."""
        return self.kopecks / 100

    def __str__(self):
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"

    def __eq__(self, other):
        return isinstance(other, Money) and self.kopecks == other.kopecks

    def __hash__(self):
        return hash(self.kopecks)


if __name__ == "__main__":
    m1 = Money(1250)
    m2 = Money.from_float(3.5)
    m3 = Money.from_string("12.50")
    print(m1, m2, m3, m1 == m3, m2.to_float())
