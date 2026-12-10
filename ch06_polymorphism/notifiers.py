"""Задача 6.2: система сповіщень."""
from abc import ABC, abstractmethod


class Notifier(ABC):
    """Базовий сповіщувач: send(to, text) повертає рядок надісланого повідомлення."""

    def send(self, to: str, text: str) -> str:
        """Валідує дані та делегує форматування нащадку."""
        if not to:
            raise ValueError("Одержувач не вказаний")
        if not isinstance(text, str):
            raise TypeError("Текст має бути рядком")
        return self._deliver(to, text)

    @abstractmethod
    def _deliver(self, to: str, text: str) -> str:
        """Канал-специфічна доставка."""


class EmailNotifier(Notifier):
    """Надсилає листом."""

    def _deliver(self, to, text):
        return f"EMAIL to {to}: {text}"


class SmsNotifier(Notifier):
    """Надсилає SMS; текст обрізається до 20 символів."""

    LIMIT = 20

    def _deliver(self, to, text):
        return f"SMS to {to}: {text[:self.LIMIT]}"


class PushNotifier(Notifier):
    """Надсилає push-сповіщення."""

    def _deliver(self, to, text):
        return f"PUSH to {to}: {text}"


def broadcast(notifiers, to: str, text: str) -> list:
    """Розсилає повідомлення всіма сповіщувачами, повертає список результатів."""
    return [n.send(to, text) for n in notifiers]


if __name__ == "__main__":
    for line in broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()],
                          "bob", "Привіт! Це довге повідомлення для тесту."):
        print(line)
