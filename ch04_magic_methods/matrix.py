"""Задача 4.4 — матриця."""
from numbers import Real


class Matrix:
    def __init__(self, rows):
        try:
            data = [list(r) for r in rows]
        except TypeError:
            raise ValueError("Матриця має бути послідовністю рядків")
        if not data or not data[0]:
            raise ValueError("Матриця не може бути порожньою")
        width = len(data[0])
        for r in data:
            if len(r) != width:
                raise ValueError("Усі рядки мають мати однакову довжину")
            for v in r:
                if isinstance(v, bool) or not isinstance(v, Real):
                    raise ValueError(f"Елемент має бути числом, отримано {v!r}")
        self._data = data

    @property
    def shape(self):
        return len(self._data), len(self._data[0])

    def __str__(self):
        return "\n".join(" ".join(str(v) for v in r) for r in self._data)

    def __repr__(self):
        return f"Matrix({self._data!r})"

    def __getitem__(self, idx):
        if isinstance(idx, tuple):
            i, j = idx
            return self._data[i][j]
        return list(self._data[idx])

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._data == other._data

    __hash__ = None

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Розміри матриць не збігаються")
        return Matrix([[a + b for a, b in zip(r1, r2)]
                       for r1, r2 in zip(self._data, other._data)])

    def __mul__(self, other):
        if isinstance(other, Matrix):
            if self.shape[1] != other.shape[0]:
                raise ValueError("Кількість стовпців першої матриці має дорівнювати кількості рядків другої")
            cols = list(zip(*other._data))
            return Matrix([[sum(a * b for a, b in zip(r, c)) for c in cols]
                           for r in self._data])
        if isinstance(other, Real) and not isinstance(other, bool):
            return Matrix([[v * other for v in r] for r in self._data])
        return NotImplemented

    def __rmul__(self, other):
        if isinstance(other, Real) and not isinstance(other, bool):
            return self * other
        return NotImplemented


if __name__ == "__main__":
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[0, 1], [1, 0]])
    print(a + b, a * 2, 2 * a, a * b, a[0, 1], a == b, sep="\n---\n")
    print(repr(a))
