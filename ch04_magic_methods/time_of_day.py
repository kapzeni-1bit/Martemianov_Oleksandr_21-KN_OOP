"""Задача 4.3 — клас Time (год, хв, сек)."""
from functools import total_ordering


@total_ordering
class Time:
    def __init__(self, hours=0, minutes=0, seconds=0):
        for v in (hours, minutes, seconds):
            if not isinstance(v, int) or isinstance(v, bool):
                raise ValueError("Години, хвилини й секунди мають бути цілими")
            if v < 0:
                raise ValueError("Значення часу не можуть бути від'ємними")
        total = hours * 3600 + minutes * 60 + seconds
        self._total = total
        self.hours, rest = divmod(total, 3600)
        self.minutes, self.seconds = divmod(rest, 60)

    @classmethod
    def _from_seconds(cls, total):
        return cls(0, 0, max(0, total))

    @property
    def total_seconds(self):
        return self._total

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self):
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return Time._from_seconds(self._total + other._total)

    def __sub__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return Time._from_seconds(self._total - other._total)

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self):
        return hash(self._total)


if __name__ == "__main__":
    a, b = Time(1, 30, 45), Time(0, 45, 30)
    print(a, b, a + b, a - b, b - a, a > b, Time(0, 90, 120), repr(a))
