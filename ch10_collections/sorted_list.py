"""Задача 10.6: завжди відсортована колекція."""
from bisect import bisect_left, insort
from collections.abc import Sequence


class SortedList(Sequence):
    """Відсортований список із двійковим пошуком."""

    def __init__(self, iterable=()):
        self._data = sorted(iterable)

    def add(self, value) -> None:
        """Додає елемент зі збереженням порядку."""
        insort(self._data, value)

    def remove(self, value) -> None:
        """Видаляє елемент; ValueError, якщо його немає."""
        i = bisect_left(self._data, value)
        if i == len(self._data) or self._data[i] != value:
            raise ValueError(f"{value!r} немає у списку")
        del self._data[i]

    def __contains__(self, value) -> bool:
        i = bisect_left(self._data, value)
        return i < len(self._data) and self._data[i] == value

    def __len__(self) -> int:
        return len(self._data)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return SortedList(self._data[index])
        return self._data[index]

    def __iter__(self):
        return iter(self._data)

    def __repr__(self) -> str:
        return f"SortedList({self._data!r})"


if __name__ == "__main__":
    s = SortedList([5, 1, 3])
    s.add(2)
    print(s, 3 in s, len(s), s[0])
    s.remove(1)
    print(s)
