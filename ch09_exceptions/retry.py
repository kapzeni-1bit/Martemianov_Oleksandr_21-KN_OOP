"""Задача 9.4: повторні спроби виклику функції."""


class RetryError(Exception):
    """Усі спроби вичерпано; errors — список зібраних помилок."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"Усі {len(self.errors)} спроб(и) невдалі")


def retry(fn, attempts, exceptions=(Exception,)):
    """Викликає fn до першого успіху, максимум attempts разів.

    Ловить лише винятки з `exceptions`; інші проходять одразу.
    Після вичерпання спроб кидає RetryError зі списком помилок.
    """
    if attempts < 1:
        raise ValueError("attempts має бути >= 1")
    errors = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as e:
            errors.append(e)
    raise RetryError(errors)


if __name__ == "__main__":
    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError(f"збій #{calls['n']}")
        return "успіх"

    print(retry(flaky, 5, (ConnectionError,)))
    try:
        retry(lambda: 1 / 0, 3, (ZeroDivisionError,))
    except RetryError as e:
        print(e, e.errors)
