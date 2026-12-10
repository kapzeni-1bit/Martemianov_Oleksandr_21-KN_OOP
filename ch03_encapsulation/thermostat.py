"""Задача 3.6: термостат із обмеженням (clamp) цільової температури."""


class Thermostat:
    """Термостат; цільова температура обмежується діапазоном [min_t, max_t]."""

    def __init__(self, min_t, max_t, target=None):
        """Створює термостат. За замовчуванням ціль = min_t."""
        if min_t > max_t:
            raise ValueError("min_t не може бути більшим за max_t")
        self._min_t = min_t
        self._max_t = max_t
        self.target = min_t if target is None else target

    @property
    def min_t(self):
        """Нижня межа (лише читання)."""
        return self._min_t

    @property
    def max_t(self):
        """Верхня межа (лише читання)."""
        return self._max_t

    @property
    def target(self):
        """Цільова температура."""
        return self._target

    @target.setter
    def target(self, value):
        """Встановлює ціль, обмежуючи її діапазоном (без помилки)."""
        self._target = max(self._min_t, min(self._max_t, value))

    def heating_needed(self, current):
        """True, якщо поточна температура нижча за цільову."""
        return current < self._target


if __name__ == "__main__":
    th = Thermostat(10, 30, 22)
    print(th.target, th.heating_needed(18))
    th.target = 100
    print(th.target)
    th.target = -5
    print(th.target, th.heating_needed(10))
