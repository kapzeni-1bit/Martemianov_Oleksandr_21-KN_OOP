"""Задача 10.10: склад на основі MutableMapping."""
from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Відображення sku -> кількість (невід'ємне ціле)."""

    def __init__(self, *args, **kwargs):
        self._data = {}
        self.update(*args, **kwargs)

    @staticmethod
    def _check(qty):
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("кількість має бути цілим")
        if qty < 0:
            raise ValueError("кількість не може бути від'ємною")

    def __getitem__(self, sku):
        return self._data[sku]

    def __setitem__(self, sku, qty):
        self._check(qty)
        self._data[sku] = qty

    def __delitem__(self, sku):
        del self._data[sku]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"Inventory({self._data!r})"

    def total(self) -> int:
        """Загальна кількість одиниць."""
        return sum(self._data.values())


if __name__ == "__main__":
    inv = Inventory({"a": 2, "b": 3})
    inv.update(c=5)
    print(inv, inv.total(), inv.get("z", 0), inv.pop("a"), list(inv.items()))
    print(inv == {"b": 3, "c": 5})
