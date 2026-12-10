"""Задача 6.3: качина (duck) типізація — класи без спільного предка."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Quoter(Protocol):
    """Структурний протокол: будь-що з методом quote()."""

    def quote(self) -> str: ...


class Duck:
    """Качка."""

    def quote(self) -> str:
        return "Кря!"


class Robot:
    """Робот."""

    def quote(self) -> str:
        return "Біп-буп."


class Person:
    """Людина з іменем."""

    def __init__(self, name: str = "Іван"):
        self.name = name

    def quote(self) -> str:
        return f"Я {self.name}."


def chorus(objs) -> list:
    """Збирає цитати; об'єкти без викликаного quote пропускаються."""
    result = []
    for obj in objs:
        method = getattr(obj, "quote", None)
        if callable(method):
            result.append(method())
    return result


if __name__ == "__main__":
    print(chorus([Duck(), Robot(), Person("Олена"), 42, "рядок", None]))
    print(isinstance(Duck(), Quoter), isinstance(42, Quoter))
