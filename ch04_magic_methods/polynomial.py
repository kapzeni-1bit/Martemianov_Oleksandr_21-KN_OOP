"""Задача 4.6 — многочлен (коефіцієнти від a0)."""
from numbers import Real


class Polynomial:
    def __init__(self, coeffs):
        try:
            c = list(coeffs)
        except TypeError:
            raise ValueError("Коефіцієнти мають бути послідовністю")
        if not c:
            raise ValueError("Потрібен щонайменше один коефіцієнт")
        for v in c:
            if isinstance(v, bool) or not isinstance(v, Real):
                raise ValueError(f"Коефіцієнт має бути числом, отримано {v!r}")
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.coeffs = tuple(c)

    @property
    def degree(self):
        return len(self.coeffs) - 1

    def __str__(self):
        parts = []
        for i, a in enumerate(self.coeffs):
            if a == 0 and len(self.coeffs) > 1:
                continue
            mag = abs(a)
            if i == 0:
                body = f"{mag:g}"
            else:
                num = "" if mag == 1 else f"{mag:g}"
                body = f"{num}x" if i == 1 else f"{num}x^{i}"
            if not parts:
                parts.append(("-" if a < 0 else "") + body)
            else:
                parts.append(("- " if a < 0 else "+ ") + body)
        return " ".join(parts)

    def __repr__(self):
        return f"Polynomial({list(self.coeffs)!r})"

    def __add__(self, other):
        if isinstance(other, Real) and not isinstance(other, bool):
            other = Polynomial([other])
        if not isinstance(other, Polynomial):
            return NotImplemented
        n = max(len(self.coeffs), len(other.coeffs))
        a = self.coeffs + (0,) * (n - len(self.coeffs))
        b = other.coeffs + (0,) * (n - len(other.coeffs))
        return Polynomial([x + y for x, y in zip(a, b)])

    __radd__ = __add__

    def __mul__(self, other):
        if isinstance(other, Real) and not isinstance(other, bool):
            other = Polynomial([other])
        if not isinstance(other, Polynomial):
            return NotImplemented
        res = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                res[i + j] += a * b
        return Polynomial(res)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self.coeffs == other.coeffs

    def __hash__(self):
        return hash(self.coeffs)

    def __call__(self, x):
        result = 0
        for a in reversed(self.coeffs):
            result = result * x + a
        return result


if __name__ == "__main__":
    p = Polynomial([1, 0, 2])
    q = Polynomial([0, 1])
    print(p, "|", q, "|", p + q, "|", p * q, "|", p(2), "|", p.degree)
    print(repr(p))
