"""Задача 4.1 — двовимірний вектор."""
import math
from numbers import Real


class Vector:
    def __init__(self, x, y):
        for v in (x, y):
            if isinstance(v, bool) or not isinstance(v, Real):
                raise ValueError(f"Координата має бути числом, отримано {v!r}")
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        if isinstance(k, bool) or not isinstance(k, Real):
            return NotImplemented
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def dot(self, other):
        if not isinstance(other, Vector):
            raise ValueError("dot() приймає лише Vector")
        return self.x * other.x + self.y * other.y


if __name__ == "__main__":
    a, b = Vector(3, 4), Vector(1, 2)
    print(a, b, a + b, a - b, a * 2, 2 * a, -a, abs(a), a == Vector(3, 4), a.dot(b))
    print(repr(a))
