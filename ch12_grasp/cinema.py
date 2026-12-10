"""Задача 12.10 — Кінотеатр: доменна модель.

Таблиця відповідальностей:
| Відповідальність                     | Клас              | Принцип GRASP        |
|--------------------------------------|-------------------|----------------------|
| Знати місця сеансу та їх зайнятість  | Session           | Information Expert   |
| Обчислити ціну місця                 | PriceRule         | Polymorphism         |
| Створити бронь                       | Session           | Creator              |
| Зберігати/шукати броні               | BookingRepository | Pure Fabrication     |
| Прийняти запит і сформувати відповідь| BookingController| Controller           |
| Не залежати від конкретного правила  | Session/PriceRule | Protected Variations |
"""

from abc import ABC, abstractmethod


class SeatError(Exception):
    """Базова помилка бронювання місць."""


class SeatTakenError(SeatError):
    """Місце вже зайняте."""


class SeatNotFoundError(SeatError):
    """Такого місця немає."""


class PriceRule(ABC):
    """Інтерфейс правила ціни (Polymorphism)."""

    @abstractmethod
    def price(self, base):
        """Повертає ціну місця від базової."""


class Standard(PriceRule):
    """Стандартне місце: базова ціна."""

    def price(self, base):
        """Повертає базову ціну."""
        return base


class Vip(PriceRule):
    """VIP-місце: базова ціна ×2."""

    def price(self, base):
        """Повертає подвійну ціну."""
        return base * 2


class Booking:
    """Бронь місця."""

    def __init__(self, session_title, seat, price):
        """Створює бронь."""
        self._session_title = session_title
        self._seat = seat
        self._price = price

    def seat(self):
        """Повертає місце."""
        return self._seat

    def price(self):
        """Повертає сплачену ціну."""
        return self._price

    def session_title(self):
        """Повертає назву сеансу."""
        return self._session_title


class Session:
    """Сеанс. Information Expert щодо місць, Creator броней."""

    def __init__(self, title, base_price, seats):
        """Приймає {місце: PriceRule}."""
        if base_price < 0:
            raise ValueError("base_price must be >= 0")
        self._title = title
        self._base_price = base_price
        self._seats = dict(seats)
        self._taken = set()

    def reserve(self, seat):
        """Бронює місце й повертає Booking; помилка — SeatError."""
        if seat not in self._seats:
            raise SeatNotFoundError(f"seat {seat} does not exist")
        if seat in self._taken:
            raise SeatTakenError(f"seat {seat} is taken")
        self._taken.add(seat)
        return Booking(self._title, seat, self._seats[seat].price(self._base_price))


class BookingRepository:
    """Pure Fabrication: зберігання броней."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._items = []

    def save(self, booking):
        """Зберігає бронь."""
        self._items.append(booking)

    def all(self):
        """Повертає кортеж усіх броней."""
        return tuple(self._items)

    def revenue(self):
        """Повертає сумарну виручку."""
        return sum(b.price() for b in self._items)


if __name__ == "__main__":
    s = Session("Дюна", 100, {"A1": Standard(), "V1": Vip()})
    print(s.reserve("V1").price())
