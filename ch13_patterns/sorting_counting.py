"""Задача 13.6 (розширення) — стратегія, що лічить порівняння.

Strategy + Decorator: обгортає будь-яку стратегію, не змінюючи її код.
"""

from .sorting import BubbleSort, SortStrategy


class _Counted:
    """Обгортка елемента, що рахує кожне порівняння ``<``."""

    __slots__ = ("value", "owner")

    def __init__(self, value, owner):
        self.value = value
        self.owner = owner

    def __lt__(self, other):
        self.owner.comparisons += 1
        return self.value < other.value


class CountingStrategy(SortStrategy):
    """Лічильник порівнянь поверх довільної стратегії."""

    def __init__(self, inner: SortStrategy):
        if not isinstance(inner, SortStrategy):
            raise TypeError("inner must be a SortStrategy")
        self.inner = inner
        self.comparisons = 0

    def sort(self, data):
        self.comparisons = 0
        wrapped = [_Counted(x, self) for x in data]
        return [w.value for w in self.inner.sort(wrapped)]


if __name__ == "__main__":
    c = CountingStrategy(BubbleSort())
    print(c.sort([3, 2, 1]), "comparisons:", c.comparisons)
