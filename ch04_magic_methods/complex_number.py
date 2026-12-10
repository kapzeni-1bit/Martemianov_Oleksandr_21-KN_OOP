"""Задача 4.5 — комплексне число."""
import math
from numbers import Real


def _is_real(v):
    return isinstance(v, Real) and not isinstance(v, bool)


class Complex:
    def __init__(self, re=0, im=0):
        if not _is_real(re) or not _is_real(im):
            raise ValueError("Дійсна й уявна частини мають бути числами")
        self.re = re
        self.im = im

    @staticmethod
    def _coerce(other):
        if isinstance(other, Complex):
            return other
        if _is_real(other):
            return Complex(other, 0)
        return None

    def __str__(self):
        sign = "-" if self.im < 0 else "+"
        return f"{self.re} {sign} {abs(self.im)}i"

    def __repr__(self):
        return f"Complex({self.re!r}, {self.im!r})"

    def __add__(self, other):
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, other):
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self.re - o.re, self.im - o.im)

    def __rsub__(self, other):
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return o - self

    def __mul__(self, other):
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return Complex(self.re * o.re - self.im * o.im,
                       self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def __neg__(self):
        return Complex(-self.re, -self.im)

    def __abs__(self):
        return math.hypot(self.re, self.im)

    def conjugate(self):
        return Complex(self.re, -self.im)

    def __eq__(self, other):
        o = self._coerce(other)
        if o is None:
            return NotImplemented
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))


if __name__ == "__main__":
    c = Complex(3, 4)
    print(c, c + 2, 2 + c, c - 1, 1 - c, c * Complex(1, 1), abs(c), c.conjugate(), c == Complex(3, 4))
    print(repr(c))
