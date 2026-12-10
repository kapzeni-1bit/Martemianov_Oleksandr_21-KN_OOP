"""Задача 7.10: інтерфейси Readable / Writable."""
from abc import ABC, abstractmethod


class Readable(ABC):
    """Можна читати."""

    @abstractmethod
    def read(self) -> str: ...


class Writable(ABC):
    """Можна писати."""

    @abstractmethod
    def write(self, text: str) -> None: ...


class MemoryFile(Readable, Writable):
    """Файл у пам'яті: читання й запис."""

    def __init__(self, content: str = ""):
        self._content = content

    def read(self) -> str:
        return self._content

    def write(self, text: str) -> None:
        self._content += text


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, content: str = ""):
        self._content = content

    def read(self) -> str:
        return self._content


def copy(src, dst) -> int:
    """Копіює вміст src у dst; TypeError, якщо типи не підходять."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело має бути Readable")
    if not isinstance(dst, Writable):
        raise TypeError("Ціль має бути Writable")
    text = src.read()
    dst.write(text)
    return len(text)


if __name__ == "__main__":
    a, b = ReadOnlyFile("привіт"), MemoryFile()
    print(copy(a, b), b.read())
    try:
        copy(a, a)
    except TypeError as e:
        print("TypeError:", e)
