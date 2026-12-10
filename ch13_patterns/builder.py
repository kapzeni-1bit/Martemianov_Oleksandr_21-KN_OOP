"""Задача 13.3 — патерн Builder (+ Director)."""

from dataclasses import dataclass

SIZES = ("small", "medium", "large")


@dataclass(frozen=True)
class Pizza:
    """Незмінний продукт: піца."""

    size: str
    sauce: str
    toppings: tuple = ()


class PizzaBuilder:
    """Builder: покроково збирає піцу та перевіряє обов'язкові параметри."""

    def __init__(self):
        self._size = None
        self._sauce = None
        self._toppings = []

    def size(self, value):
        if value not in SIZES:
            raise ValueError(f"size must be one of {SIZES}")
        self._size = value
        return self

    def sauce(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("sauce must be a non-empty string")
        self._sauce = value
        return self

    def topping(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("topping must be a non-empty string")
        self._toppings.append(value)
        return self

    def build(self) -> Pizza:
        """Повернути ``Pizza``; без розміру/соусу → ``ValueError``."""
        if self._size is None:
            raise ValueError("size is required")
        if self._sauce is None:
            raise ValueError("sauce is required")
        return Pizza(self._size, self._sauce, tuple(self._toppings))


class PizzaDirector:
    """Director: готові рецепти поверх будь-якого білдера."""

    def __init__(self, builder_factory=PizzaBuilder):
        self._factory = builder_factory

    def margherita(self):
        return (self._factory().size("medium").sauce("tomato")
                .topping("mozzarella").topping("basil").build())

    def pepperoni(self):
        return (self._factory().size("large").sauce("tomato")
                .topping("mozzarella").topping("pepperoni").build())


if __name__ == "__main__":
    print(PizzaDirector().margherita())
    print(PizzaBuilder().size("small").sauce("pesto").build())
