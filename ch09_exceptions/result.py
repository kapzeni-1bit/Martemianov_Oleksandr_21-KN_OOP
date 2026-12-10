"""Задача 9.9: патерн Result (ok / err)."""


class UnwrapError(Exception):
    """unwrap() викликано для err; error — збережена помилка."""

    def __init__(self, error):
        self.error = error
        super().__init__(f"unwrap() для err: {error!r}")


class Result:
    """Результат операції: або значення (ok), або помилка (err)."""

    def __init__(self, value=None, error=None, is_ok=True):
        self._value = value
        self._error = error
        self._is_ok = is_ok

    @classmethod
    def ok(cls, value):
        """Створює успішний результат."""
        return cls(value=value, is_ok=True)

    @classmethod
    def err(cls, error):
        """Створює результат-помилку."""
        return cls(error=error, is_ok=False)

    def is_ok(self):
        """True, якщо результат успішний."""
        return self._is_ok

    @property
    def error(self):
        """Збережена помилка (None для ok)."""
        return self._error

    def map(self, fn):
        """Застосовує fn до значення ok; err залишається без змін."""
        if self._is_ok:
            return Result.ok(fn(self._value))
        return self

    def unwrap(self):
        """Повертає значення або кидає UnwrapError для err."""
        if not self._is_ok:
            raise UnwrapError(self._error)
        return self._value

    def unwrap_or(self, default):
        """Повертає значення або default для err."""
        return self._value if self._is_ok else default

    def __repr__(self):
        return f"ok({self._value!r})" if self._is_ok else f"err({self._error!r})"


def safe_div(a, b):
    """Ділення, що повертає Result замість винятку."""
    try:
        return Result.ok(a / b)
    except ZeroDivisionError as e:
        return Result.err(e)


def parse_int(s):
    """Перетворення рядка на int, що повертає Result."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as e:
        return Result.err(e)


if __name__ == "__main__":
    print(safe_div(6, 3).map(lambda x: x * 10))
    print(safe_div(1, 0), safe_div(1, 0).unwrap_or(-1))
    print(parse_int("42"), parse_int("abc"))
    try:
        parse_int("x").unwrap()
    except UnwrapError as e:
        print("UnwrapError:", e)
