"""Задача 9.7: контрактне програмування (requires / ensures)."""

import functools


class ContractError(Exception):
    """Порушення контракту; kind — 'requires' або 'ensures', func — ім'я функції."""

    def __init__(self, kind, func, message):
        self.kind = kind
        self.func = func
        self.message = message
        super().__init__(f"{kind} {func}: {message}")


def requires(pred, msg):
    """Передумова: pred(*args, **kwargs) має бути істинним."""

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError("requires", fn.__name__, msg)
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(pred, msg):
    """Постумова: pred(result, *args, **kwargs) має бути істинним."""

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError("ensures", fn.__name__, msg)
            return result

        return wrapper

    return decorator


@requires(lambda n: n >= 0, "n має бути >= 0")
@ensures(lambda r, n: r * r <= n < (r + 1) * (r + 1), "r*r <= n < (r+1)^2")
def isqrt(n):
    """Цілий квадратний корінь (бінарний пошук)."""
    lo, hi = 0, n + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


class Stack:
    """Простий стек із контрактом на pop."""

    def __init__(self):
        self._items = []

    def push(self, x):
        """Додає елемент на вершину."""
        self._items.append(x)

    def __len__(self):
        return len(self._items)

    @requires(lambda self: len(self._items) > 0, "стек не має бути порожнім")
    def pop(self):
        """Знімає й повертає верхній елемент."""
        return self._items.pop()


if __name__ == "__main__":
    print(isqrt(17))
    for action in (lambda: isqrt(-1), Stack().pop):
        try:
            action()
        except ContractError as e:
            print("ContractError:", e)
