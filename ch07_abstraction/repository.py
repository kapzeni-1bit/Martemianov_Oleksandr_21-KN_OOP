"""Задача 7.6: Repository та InMemoryRepository для Student."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Сутність «студент»."""
    id: int
    name: str


class Repository(ABC):
    """Інтерфейс репозиторію сутностей з полем id."""

    @abstractmethod
    def add(self, entity): ...

    @abstractmethod
    def get(self, id): ...

    @abstractmethod
    def all(self) -> list: ...

    @abstractmethod
    def remove(self, id): ...


class InMemoryRepository(Repository):
    """Репозиторій у пам'яті; дублікат id -> ValueError."""

    def __init__(self):
        self._items = {}

    def add(self, entity):
        if entity.id in self._items:
            raise ValueError(f"Дублікат id: {entity.id}")
        self._items[entity.id] = entity

    def get(self, id):
        if id not in self._items:
            raise KeyError(id)
        return self._items[id]

    def all(self) -> list:
        return list(self._items.values())

    def remove(self, id):
        if id not in self._items:
            raise KeyError(id)
        del self._items[id]


if __name__ == "__main__":
    r = InMemoryRepository()
    r.add(Student(1, "Оля"))
    r.add(Student(2, "Іван"))
    print(r.all())
    r.remove(1)
    print(r.get(2))
