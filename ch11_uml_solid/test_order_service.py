"""Тести до задачі 11.8 (на фейках, без БД і SMTP)."""
import pytest

from ch11_uml_solid.order_service import (
    FakeNotifier,
    InMemoryRepository,
    Notifier,
    Order,
    OrderRepository,
    OrderService,
)


def make():
    repo, notifier = InMemoryRepository(), FakeNotifier()
    return OrderService(repo, notifier), repo, notifier


def test_place_saves_and_notifies():
    svc, repo, notifier = make()
    order = Order(1, "anna", 100)
    svc.place(order)
    assert repo.orders == [order]
    assert notifier.sent == [("anna", "Замовлення 1 прийнято")]


def test_multiple_orders():
    svc, repo, notifier = make()
    svc.place(Order(1, "a", 1))
    svc.place(Order(2, "b", 2))
    assert [o.id for o in repo.orders] == [1, 2]
    assert len(notifier.sent) == 2


def test_extension_new_implementation_without_changes():
    class FailingRepo(OrderRepository):
        def save(self, order):
            raise RuntimeError("db down")

    notifier = FakeNotifier()
    svc = OrderService(FailingRepo(), notifier)
    with pytest.raises(RuntimeError):
        svc.place(Order(1, "a", 1))
    assert notifier.sent == []  # сповіщення не йде, якщо збереження впало


def test_invalid_dependencies():
    with pytest.raises(TypeError):
        OrderService(object(), FakeNotifier())
    with pytest.raises(TypeError):
        OrderService(InMemoryRepository(), object())


def test_invalid_order():
    with pytest.raises(ValueError):
        Order(1, "", 10)
    with pytest.raises(ValueError):
        Order(1, "a", 0)
    svc, _, _ = make()
    with pytest.raises(TypeError):
        svc.place("not an order")


def test_fakes_follow_abstractions():
    assert isinstance(InMemoryRepository(), OrderRepository)
    assert isinstance(FakeNotifier(), Notifier)
