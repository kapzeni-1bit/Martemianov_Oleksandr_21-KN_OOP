"""Задача 6.8: параметричний поліморфізм (Generics)."""
from typing import Any, Callable, Generic, Iterable, Iterator, Optional, TypeVar

T = TypeVar("T")


def largest(items: Iterable[T], key: Optional[Callable[[T], Any]] = None) -> T:
    """Найбільший елемент (числа, рядки, об'єкти з __lt__); ValueError, якщо порожньо."""
    items = list(items)
    if not items:
        raise ValueError("Колекція порожня")
    key = key or (lambda x: x)
    best = items[0]
    for item in items[1:]:
        if key(best) < key(item):
            best = item
    return best


class Version:
    """Приклад власного класу, що порівнюється лише через __lt__."""

    def __init__(self, major: int, minor: int = 0):
        self.major, self.minor = major, minor

    def __lt__(self, other: "Version") -> bool:
        return (self.major, self.minor) < (other.major, other.minor)

    def __repr__(self):
        return f"Version({self.major}.{self.minor})"


class TypedList(Generic[T]):
    """Список, що приймає лише елементи заданого типу (TypeError інакше)."""

    def __init__(self, item_type: type):
        self.item_type = item_type
        self._items: list = []

    def append(self, item: T) -> None:
        """Додає елемент, якщо він потрібного типу."""
        if not isinstance(item, self.item_type):
            raise TypeError(
                f"Очікується {self.item_type.__name__}, отримано {type(item).__name__}")
        self._items.append(item)

    def extend(self, items: Iterable[T]) -> None:
        """Додає кілька елементів; при помилці нічого не додається."""
        items = list(items)
        for it in items:
            if not isinstance(it, self.item_type):
                raise TypeError(f"Неприпустимий елемент: {it!r}")
        self._items.extend(items)

    def __getitem__(self, i):
        return self._items[i]

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)


if __name__ == "__main__":
    print(largest([3, 9, 2]), largest(["a", "zz", "b"]),
          largest([Version(1, 2), Version(2), Version(1, 9)]))
    print(largest(["aaa", "b", "cc"], key=len))
    tl = TypedList(int)
    tl.append(1)
    try:
        tl.append("x")
    except TypeError as e:
        print("Помилка:", e)
