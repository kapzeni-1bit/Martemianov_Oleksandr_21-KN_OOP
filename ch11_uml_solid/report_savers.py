"""Задача 11.4: реалізації Saver."""
from ch11_uml_solid.report import Saver


class MemorySaver(Saver):
    """Зберігає в пам'яті — для тестів."""

    def __init__(self):
        self.saved: list[str] = []

    def save(self, content: str) -> None:
        if not isinstance(content, str):
            raise TypeError("content має бути рядком")
        self.saved.append(content)


class FileSaver(Saver):
    """Зберігає у файл."""

    def __init__(self, path):
        self.path = path

    def save(self, content: str) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(content)


if __name__ == "__main__":
    s = MemorySaver()
    s.save("hello")
    print(s.saved)
