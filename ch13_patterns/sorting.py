"""Задача 13.6 — патерн Strategy (алгоритми сортування)."""

from abc import ABC, abstractmethod


class SortStrategy(ABC):
    """Strategy: інтерфейс алгоритму сортування (повертає новий список).

    Алгоритми порівнюють елементи лише через ``<``.
    """

    @abstractmethod
    def sort(self, data):
        """Повернути відсортовану копію ``data``."""


class BubbleSort(SortStrategy):
    def sort(self, data):
        a = list(data)
        n = len(a)
        for i in range(n):
            swapped = False
            for j in range(n - 1 - i):
                if a[j + 1] < a[j]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
            if not swapped:
                break
        return a


class InsertionSort(SortStrategy):
    def sort(self, data):
        a = list(data)
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and key < a[j]:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return a


class MergeSort(SortStrategy):
    def sort(self, data):
        a = list(data)
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left, right = self.sort(a[:mid]), self.sort(a[mid:])
        out, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if right[j] < left[i]:
                out.append(right[j])
                j += 1
            else:
                out.append(left[i])
                i += 1
        return out + left[i:] + right[j:]


class Sorter:
    """Context: використовує стратегію, яку можна змінити під час роботи."""

    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    @property
    def strategy(self):
        return self._strategy

    @strategy.setter
    def strategy(self, value):
        if not isinstance(value, SortStrategy):
            raise TypeError("strategy must be a SortStrategy")
        self._strategy = value

    def sort(self, data):
        return self._strategy.sort(data)


if __name__ == "__main__":
    s = Sorter(BubbleSort())
    print(s.sort([3, 1, 2]))
    s.strategy = MergeSort()
    print(s.sort([5, 4, 3, 2, 1]))
