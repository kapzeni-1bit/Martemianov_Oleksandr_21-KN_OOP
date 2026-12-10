"""Задача 3.2: температура з Цельсієм і Фаренгейтом."""

ABSOLUTE_ZERO_C = -273.15


class Temperature:
    """Температура; зберігається у градусах Цельсія."""

    def __init__(self, celsius=0.0):
        """Створює температуру в °C (не нижче -273.15)."""
        self.celsius = celsius

    @property
    def celsius(self):
        """Температура в °C."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Встановлює °C; нижче абсолютного нуля заборонено."""
        if value < ABSOLUTE_ZERO_C:
            raise ValueError("Температура нижча за абсолютний нуль")
        self._celsius = float(value)

    @property
    def fahrenheit(self):
        """Температура в °F (обчислюється з °C)."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Встановлює температуру в °F (з перевіркою через °C)."""
        self.celsius = (value - 32) * 5 / 9


if __name__ == "__main__":
    t = Temperature(100)
    print(t.celsius, t.fahrenheit)
    t.fahrenheit = 32
    print(t.celsius)
    try:
        t.celsius = -300
    except ValueError as e:
        print("Помилка:", e)
