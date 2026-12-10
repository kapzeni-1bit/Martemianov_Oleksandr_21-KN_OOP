"""Задача 11.8 (D): інверсія залежностей для OrderService."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Order:
    id: int
    customer: str
    total: float

    def __post_init__(self):
        if not self.customer:
            raise ValueError("customer не може бути порожнім")
        if self.total <= 0:
            raise ValueError("total має бути додатним")


# ---- Абстракції ----
class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None: ...


class Notifier(ABC):
    @abstractmethod
    def send(self, to: str, message: str) -> None: ...


# ---- «Поганий» дизайн: залежність від конкретних класів ----
class MySqlRepository(OrderRepository):
    def save(self, order: Order) -> None:
        print(f"[MySQL] INSERT order {order.id}")


class SmtpEmailer(Notifier):
    def send(self, to: str, message: str) -> None:
        print(f"[SMTP] to={to}: {message}")


class LegacyOrderService:
    def __init__(self):
        self.repo = MySqlRepository()   # жорстка залежність
        self.emailer = SmtpEmailer()    # жорстка залежність

    def place(self, order: Order):
        self.repo.save(order)
        self.emailer.send(order.customer, f"Замовлення {order.id} прийнято")


# ---- Хороший дизайн: залежності ін'єктуються ----
class OrderService:
    def __init__(self, repo: OrderRepository, notifier: Notifier):
        if not isinstance(repo, OrderRepository):
            raise TypeError("repo має бути OrderRepository")
        if not isinstance(notifier, Notifier):
            raise TypeError("notifier має бути Notifier")
        self._repo = repo
        self._notifier = notifier

    def place(self, order: Order) -> None:
        if not isinstance(order, Order):
            raise TypeError("Очікується Order")
        self._repo.save(order)
        self._notifier.send(order.customer, f"Замовлення {order.id} прийнято")


# ---- Фейки для тестів ----
class InMemoryRepository(OrderRepository):
    def __init__(self):
        self.orders: list[Order] = []

    def save(self, order: Order) -> None:
        self.orders.append(order)


class FakeNotifier(Notifier):
    def __init__(self):
        self.sent: list[tuple[str, str]] = []

    def send(self, to: str, message: str) -> None:
        self.sent.append((to, message))


if __name__ == "__main__":
    OrderService(MySqlRepository(), SmtpEmailer()).place(Order(1, "anna", 100))
    repo, fake = InMemoryRepository(), FakeNotifier()
    OrderService(repo, fake).place(Order(2, "bob", 50))
    print(repo.orders, fake.sent)
