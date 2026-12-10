"""Задача 2.9: клас Pizza."""


class Pizza:
    """Піца заданого розміру з добавками."""

    BASE_PRICES = {25: 100, 30: 120, 35: 150, 40: 180}
    TOPPING_PRICE = 10

    def __init__(self, size=30, toppings=None):
        """Створює піцу.

        :param size: розмір, см (25, 30, 35 або 40)
        :param toppings: список добавок або None (тоді порожній новий список)
        :raises ValueError: якщо розмір не підтримується
        """
        if size not in Pizza.BASE_PRICES or isinstance(size, bool):
            raise ValueError(f"Непідтримуваний розмір: {size!r}")
        self.size = size
        self.toppings = [] if toppings is None else list(toppings)

    def add(self, topping):
        """Додає добавку і повертає self (для ланцюжка викликів)."""
        if not isinstance(topping, str) or not topping.strip():
            raise ValueError("добавка має бути непорожнім рядком")
        self.toppings.append(topping)
        return self

    def price(self):
        """Ціна = базова за розмір + 10 за кожну добавку."""
        return Pizza.BASE_PRICES[self.size] + Pizza.TOPPING_PRICE * len(self.toppings)


if __name__ == "__main__":
    p1 = Pizza().add("сир").add("гриби")
    p2 = Pizza(40)
    p3 = Pizza(25, ["ковбаса"])
    for p in (p1, p2, p3):
        print(p.size, p.toppings, p.price())
