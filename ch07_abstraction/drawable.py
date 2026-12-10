"""Задача 7.5: Protocol Drawable (структурна типізація)."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Протокол: будь-що з методом draw() -> str."""

    def draw(self) -> str: ...


class Circle:
    """Коло (не наслідує Drawable)."""

    def draw(self) -> str:
        return "()"


class Label:
    """Напис (не наслідує Drawable)."""

    def __init__(self, text: str):
        self.text = text

    def draw(self) -> str:
        return f"[{self.text}]"


def render_all(items) -> list:
    """Малює лише об'єкти, що відповідають протоколу Drawable."""
    return [item.draw() for item in items if isinstance(item, Drawable)]


if __name__ == "__main__":
    print(render_all([Circle(), Label("hi"), 42, "str"]))
