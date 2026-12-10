"""Задача 13.4 — патерн Adapter."""

from abc import ABC, abstractmethod


# --- сторонні (legacy) класи, які не змінюємо ---
class LegacySensor:
    """Старий датчик, що віддає градуси Фаренгейта."""

    def __init__(self, fahrenheit=32.0):
        self._f = fahrenheit

    def read_fahrenheit(self):
        return self._f


class OldLogger:
    """Старий логер із API ``write_line(level, text)``."""

    def __init__(self):
        self.lines = []

    def write_line(self, level, text):
        self.lines.append(f"[{level}] {text}")


# --- цільові інтерфейси ---
class TemperatureSensor(ABC):
    @abstractmethod
    def celsius(self) -> float:
        """Температура в °C."""


class Logger(ABC):
    @abstractmethod
    def log(self, msg):
        """Записати повідомлення."""


# --- адаптери ---
class SensorAdapter(TemperatureSensor):
    """Adapter: LegacySensor → TemperatureSensor."""

    def __init__(self, legacy):
        if not hasattr(legacy, "read_fahrenheit"):
            raise TypeError("legacy sensor must have read_fahrenheit()")
        self._legacy = legacy

    def celsius(self):
        return (self._legacy.read_fahrenheit() - 32) * 5 / 9


class LoggerAdapter(Logger):
    """Adapter: OldLogger → Logger (рівень за замовчуванням INFO)."""

    def __init__(self, old, level="INFO"):
        if not hasattr(old, "write_line"):
            raise TypeError("old logger must have write_line()")
        self._old = old
        self._level = level

    def log(self, msg):
        if not isinstance(msg, str):
            raise TypeError("msg must be str")
        self._old.write_line(self._level, msg)


def report(sensor: TemperatureSensor, logger: Logger):
    """Клієнтський код: залежить лише від абстракцій."""
    logger.log(f"temp={sensor.celsius():.1f}C")


if __name__ == "__main__":
    old = OldLogger()
    report(SensorAdapter(LegacySensor(212)), LoggerAdapter(old))
    print(old.lines)
