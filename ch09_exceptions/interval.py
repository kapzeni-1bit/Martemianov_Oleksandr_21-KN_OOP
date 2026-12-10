"""Задача 9.8: клас Interval з інваріантом lo <= hi."""


class InvariantError(Exception):
    """Порушення інваріанта; lo і hi — спроблені значення."""

    def __init__(self, lo, hi):
        self.lo = lo
        self.hi = hi
        super().__init__(f"Порушено інваріант lo <= hi: lo={lo}, hi={hi}")


class Interval:
    """Інтервал [lo, hi]; мутації, що ламають інваріант, не змінюють об'єкт."""

    def __init__(self, lo, hi):
        self._check(lo, hi)
        self.lo = lo
        self.hi = hi

    @staticmethod
    def _check(lo, hi):
        """Кидає InvariantError, якщо lo > hi."""
        if lo > hi:
            raise InvariantError(lo, hi)

    def _update(self, lo, hi):
        """Перевіряє нові межі й лише тоді застосовує їх."""
        self._check(lo, hi)
        self.lo, self.hi = lo, hi

    def shift(self, d):
        """Зсуває обидві межі на d."""
        self._update(self.lo + d, self.hi + d)

    def widen(self, k):
        """Розширює інтервал на k з кожного боку (k<0 — звужує)."""
        self._update(self.lo - k, self.hi + k)

    def set_lo(self, x):
        """Встановлює нижню межу."""
        self._update(x, self.hi)

    def __repr__(self):
        return f"Interval({self.lo}, {self.hi})"


if __name__ == "__main__":
    iv = Interval(1, 5)
    iv.shift(2)
    iv.widen(1)
    print(iv)
    for action in (lambda: iv.set_lo(100), lambda: iv.widen(-10)):
        try:
            action()
        except InvariantError as e:
            print("InvariantError:", e, "| об'єкт:", iv)
