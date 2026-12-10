"""Задача 7.8: Countdown на основі collections.abc.Sequence."""
from collections.abc import Sequence


class Countdown(Sequence):
    """Послідовність n, n-1, ..., 1. Реалізовано лише __len__ і __getitem__."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n має бути невід'ємним")
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, i):
        if isinstance(i, slice):
            return [self[j] for j in range(*i.indices(self.n))]
        if i < 0:
            i += self.n
        if not 0 <= i < self.n:
            raise IndexError("index out of range")
        return self.n - i


if __name__ == "__main__":
    c = Countdown(5)
    print(list(c), 3 in c, c.index(2), c.count(4), len(c), c[-1])
