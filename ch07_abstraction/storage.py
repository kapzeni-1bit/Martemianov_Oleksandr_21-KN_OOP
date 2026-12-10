"""Задача 7.3: інтерфейс Storage, MemoryStorage, CountingStorage, backup."""
from abc import ABC, abstractmethod


class Storage(ABC):
    """Інтерфейс сховища ключ-значення."""

    @abstractmethod
    def save(self, key, value): ...

    @abstractmethod
    def load(self, key):
        """Повертає значення; KeyError, якщо ключа немає."""

    @abstractmethod
    def delete(self, key): ...

    @abstractmethod
    def keys(self) -> list: ...


class MemoryStorage(Storage):
    """Сховище в пам'яті (словник)."""

    def __init__(self):
        self._data = {}

    def save(self, key, value):
        self._data[key] = value

    def load(self, key):
        if key not in self._data:
            raise KeyError(key)
        return self._data[key]

    def delete(self, key):
        if key not in self._data:
            raise KeyError(key)
        del self._data[key]

    def keys(self) -> list:
        return list(self._data)


class CountingStorage(Storage):
    """Обгортка над Storage, що рахує кількість операцій."""

    def __init__(self, inner: Storage):
        self._inner = inner
        self.counts = {"save": 0, "load": 0, "delete": 0, "keys": 0}

    def save(self, key, value):
        self.counts["save"] += 1
        self._inner.save(key, value)

    def load(self, key):
        self.counts["load"] += 1
        return self._inner.load(key)

    def delete(self, key):
        self.counts["delete"] += 1
        self._inner.delete(key)

    def keys(self) -> list:
        self.counts["keys"] += 1
        return self._inner.keys()

    @property
    def total(self) -> int:
        return sum(self.counts.values())


def backup(src: Storage, dst: Storage) -> int:
    """Копіює всі пари з src у dst; повертає кількість скопійованих."""
    n = 0
    for k in src.keys():
        dst.save(k, src.load(k))
        n += 1
    return n


if __name__ == "__main__":
    a, b = CountingStorage(MemoryStorage()), MemoryStorage()
    a.save("x", 1)
    a.save("y", 2)
    print(backup(a, b), b.keys(), a.counts)
