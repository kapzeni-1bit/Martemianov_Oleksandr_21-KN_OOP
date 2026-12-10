"""Задача 2.2: клас Temperature."""


class Temperature:
    """Температура в градусах Цельсія."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius=0.0):
        """Створює температуру.

        :raises ValueError: якщо значення нижче абсолютного нуля або не число
        """
        if not Temperature.is_valid(celsius):
            raise ValueError(f"Недопустима температура: {celsius!r}")
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створює об'єкт зі шкали Фаренгейта."""
        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k):
        """Створює об'єкт зі шкали Кельвіна."""
        return cls(k - 273.15)

    def to_fahrenheit(self):
        """Повертає температуру у градусах Фаренгейта."""
        return self.celsius * 9 / 5 + 32

    @staticmethod
    def is_valid(c):
        """True, якщо ``c`` — число не нижче абсолютного нуля (-273.15)."""
        if isinstance(c, bool) or not isinstance(c, (int, float)):
            return False
        return c >= Temperature.ABSOLUTE_ZERO

    def __repr__(self):
        return f"Temperature({self.celsius})"


if __name__ == "__main__":
    t1 = Temperature(25)
    t2 = Temperature.from_fahrenheit(212)
    t3 = Temperature.from_kelvin(0)
    print(t1, t1.to_fahrenheit())
    print(t2, t2.to_fahrenheit())
    print(t3, Temperature.is_valid(-300))
