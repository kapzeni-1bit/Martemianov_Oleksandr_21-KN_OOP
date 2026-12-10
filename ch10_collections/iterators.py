"""Задача 10.4: ітератор та ітерований клас."""


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі (одноразовий — вичерпується)."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n має бути невід'ємним")
        self.n = n
        self._count = 0
        self._a, self._b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._count >= self.n:
            raise StopIteration
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        self._count += 1
        return value


class Countdown:
    """Ітерований клас: кожен виклик __iter__ створює новий обхід n..1."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n має бути невід'ємним")
        self.n = n

    def __iter__(self):
        current = self.n
        while current > 0:
            yield current
            current -= 1


if __name__ == "__main__":
    f = Fibonacci(7)
    print(list(f), list(f))
    c = Countdown(3)
    print(list(c), list(c))
