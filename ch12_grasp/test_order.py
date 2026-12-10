"""Тести для order.py."""
import pytest

from ch12_grasp.order import Order, OrderLine, Product


def test_subtotal():
    assert OrderLine(Product("a", 10), 3).subtotal() == 30


def test_total_with_discount():
    o = Order(discount_pct=50)
    o.add(OrderLine(Product("a", 10), 2))
    o.add(OrderLine(Product("b", 20), 1))
    assert o.total() == 20


def test_empty_order_and_errors():
    assert Order().total() == 0
    with pytest.raises(ValueError):
        Order(101)
    with pytest.raises(ValueError):
        OrderLine(Product("a", 1), 0)
    with pytest.raises(ValueError):
        Product("a", -1)
