"""Задача 6.6: ситуативний поліморфізм через functools.singledispatch."""
from functools import singledispatch


@singledispatch
def describe(x) -> str:
    """Описує значення залежно від його типу (варіант за замовчуванням)."""
    return f"об'єкт типу {type(x).__name__}"


@describe.register
def _(x: int) -> str:
    return f"ціле число {x}"


@describe.register
def _(x: float) -> str:
    return f"дробове число {x:.2f}"


@describe.register
def _(x: str) -> str:
    return f"рядок довжини {len(x)}"


@describe.register
def _(x: list) -> str:
    return f"список з {len(x)} елементів"


@describe.register
def _(x: dict) -> str:
    return f"словник з ключами {sorted(map(str, x))}"


class Calculator:
    """Калькулятор: числа додає, рядки склеює."""

    def add(self, *args):
        """Додає числа або склеює рядки; змішані типи -> TypeError."""
        if not args:
            raise ValueError("Немає аргументів")
        if all(isinstance(a, (int, float)) for a in args):
            return sum(args)
        if all(isinstance(a, str) for a in args):
            return "".join(args)
        raise TypeError("Не можна змішувати типи")


if __name__ == "__main__":
    for v in [5, 2.5, "hello", [1, 2], {"a": 1}, (1, 2), None]:
        print(describe(v))
    c = Calculator()
    print(c.add(1, 2, 3.5), c.add("a", "b", "c"))
