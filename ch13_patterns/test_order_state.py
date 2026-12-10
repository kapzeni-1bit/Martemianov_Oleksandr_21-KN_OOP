import pytest

from ch13_patterns.order_context import Order
from ch13_patterns.order_state import InvalidTransition, OrderState


def test_happy_path():
    o = Order()
    assert o.state_name == "New"
    o.pay()
    assert o.state_name == "Paid"
    o.ship()
    assert o.state_name == "Shipped"
    o.deliver()
    assert o.state_name == "Delivered"


def test_cancel_from_new_and_paid():
    o = Order()
    o.cancel()
    assert o.state_name == "Cancelled"
    o2 = Order()
    o2.pay()
    o2.cancel()
    assert o2.state_name == "Cancelled"


@pytest.mark.parametrize("steps", [["ship"], ["deliver"], ["pay", "pay"],
                                   ["pay", "ship", "cancel"],
                                   ["pay", "ship", "deliver", "cancel"],
                                   ["cancel", "pay"]])
def test_invalid_transitions(steps):
    o = Order()
    with pytest.raises(InvalidTransition):
        for s in steps:
            getattr(o, s)()


def test_new_state_without_changing_existing():
    class Refunded(OrderState):
        name = "Refunded"

    o = Order()
    o.set_state(Refunded())
    assert o.state_name == "Refunded"
    with pytest.raises(InvalidTransition):
        o.pay()
