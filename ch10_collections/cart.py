"""Задача 10.3: кошик на dataclass з default_factory."""
from dataclasses import dataclass, field


@dataclass
class Item:
    """Позиція кошика."""

    name: str
    price: float
    qty: int = 1


@dataclass
class Cart:
    """Кошик зі списком позицій (власний список для кожного екземпляра)."""

    items: list = field(default_factory=list)

    def add(self, name: str, price: float, qty: int = 1) -> None:
        """Додає позицію; перевіряє ціну та кількість."""
        if not name:
            raise ValueError("порожня назва")
        if price < 0:
            raise ValueError("ціна не може бути від'ємною")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("кількість має бути додатним цілим")
        self.items.append(Item(name, price, qty))

    def total(self) -> float:
        """Загальна вартість кошика."""
        return sum(i.price * i.qty for i in self.items)


def mutable_default_error():
    """Намагається оголосити `items: list = []` і повертає викинуту помилку."""
    try:
        @dataclass
        class Bad:
            items: list = []
    except ValueError as exc:
        return exc
    return None


if __name__ == "__main__":
    c1, c2 = Cart(), Cart()
    c1.add("хліб", 30, 2)
    print(c1.total(), c2.items, c1.items is c2.items)
    print(mutable_default_error())
