"""Задача 7.7: Logger, його реалізації та OrderService."""
import sys
from abc import ABC, abstractmethod


class Logger(ABC):
    """Інтерфейс логера."""

    @abstractmethod
    def log(self, level: str, msg: str) -> None: ...


class ListLogger(Logger):
    """Зберігає записи (level, msg) у списку."""

    def __init__(self):
        self.records = []

    def log(self, level, msg):
        self.records.append((level, msg))


class StreamLogger(Logger):
    """Пише у потік (за замовчуванням stdout)."""

    def __init__(self, stream=None):
        self.stream = stream if stream is not None else sys.stdout

    def log(self, level, msg):
        self.stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Нічого не робить."""

    def log(self, level, msg):
        pass


class OrderService:
    """Сервіс замовлень; залежить лише від абстракції Logger."""

    def __init__(self, logger: Logger):
        self.logger = logger

    def place(self, item: str, qty: int) -> bool:
        """Успіх -> INFO; некоректне замовлення -> ERROR і ValueError."""
        if not item or qty <= 0:
            self.logger.log("ERROR", f"Некоректне замовлення: {item!r} x {qty}")
            raise ValueError("Некоректне замовлення")
        self.logger.log("INFO", f"Замовлено: {item} x {qty}")
        return True


if __name__ == "__main__":
    for lg in (ListLogger(), StreamLogger(), NullLogger()):
        svc = OrderService(lg)
        svc.place("кава", 2)
        try:
            svc.place("", 0)
        except ValueError:
            pass
        print(type(lg).__name__, getattr(lg, "records", "-"))
