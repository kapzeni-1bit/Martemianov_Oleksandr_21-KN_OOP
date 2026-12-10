"""Задача 8.7: впровадження залежностей."""
from abc import ABC, abstractmethod


class Transport(ABC):
    """Інтерфейс транспорту."""

    @abstractmethod
    def send(self, to, message):
        ...


class SmtpTransport(Transport):
    """Імітація SMTP (друкує в консоль)."""

    def send(self, to, message):
        print(f"SMTP -> {to}: {message}")


class FakeTransport(Transport):
    """Тестовий транспорт: запам'ятовує повідомлення."""

    def __init__(self):
        self._sent = []

    @property
    def sent(self):
        return tuple(self._sent)

    def send(self, to, message):
        self._sent.append((to, message))


class Notifier:
    """Сповіщувач. Зв'язок: АГРЕГАЦІЯ — transport передається ззовні
    (dependency injection) і живе незалежно від Notifier."""

    def __init__(self, transport):
        if not isinstance(transport, Transport):
            raise TypeError("transport must be a Transport")
        self._transport = transport

    def notify(self, to, message):
        if not to or not message:
            raise ValueError("recipient and message are required")
        self._transport.send(to, message)


if __name__ == "__main__":
    Notifier(SmtpTransport()).notify("a@b.c", "Hello")
