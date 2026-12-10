"""Задача 4.10 — мультимножина."""


class Bag:
    def __init__(self, items=()):
        if isinstance(items, str):
            items = list(items)
        try:
            it = iter(items)
        except TypeError:
            raise ValueError("Елементи мають бути ітерабельними")
        self._counts = {}
        for x in it:
            self._counts[x] = self._counts.get(x, 0) + 1

    def __getitem__(self, item):
        return self._counts.get(item, 0)

    def __setitem__(self, item, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("Кількість має бути невід'ємним цілим")
        if n == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = n

    def __len__(self):
        return sum(self._counts.values())

    def __contains__(self, item):
        return item in self._counts

    def __iter__(self):
        for item, n in self._counts.items():
            for _ in range(n):
                yield item

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        result = Bag()
        for item, n in self._counts.items():
            result._counts[item] = n
        for item, n in other._counts.items():
            result._counts[item] = result._counts.get(item, 0) + n
        return result

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    __hash__ = None

    def __str__(self):
        return "{" + ", ".join(f"{k}: {v}" for k, v in self._counts.items()) + "}"

    def __repr__(self):
        return f"Bag({list(self)!r})"


if __name__ == "__main__":
    b = Bag(["a", "b", "a"])
    b["c"] = 2
    print(b, len(b), b["a"], b["z"], "a" in b, list(b), b + Bag(["a"]), b == Bag(list(b)))
    print(repr(b))
