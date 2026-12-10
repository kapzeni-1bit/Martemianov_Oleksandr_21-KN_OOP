import dataclasses

import pytest
from ch08_composition.order import Order, Product

MILK = Product("milk", 30)
BREAD = Product("bread", 20)


def test_merge_same_product():
    o = Order()
    o.add(MILK, 2)
    o.add(MILK, 3)
    assert len(o.lines()) == 1 and o.lines()[0].qty == 5


def test_total():
    o = Order()
    o.add(MILK, 2)
    o.add(BREAD, 1)
    assert o.total() == 80


def test_empty_order():
    o = Order()
    assert o.total() == 0 and o.lines() == ()


def test_lines_read_only():
    o = Order()
    o.add(MILK, 1)
    assert isinstance(o.lines(), tuple)
    with pytest.raises(dataclasses.FrozenInstanceError):
        o.lines()[0].qty = 100
    assert o.total() == 30


@pytest.mark.parametrize("qty", [0, -1, 1.5])
def test_invalid_qty(qty):
    with pytest.raises(ValueError):
        Order().add(MILK, qty)


def test_invalid_product():
    with pytest.raises(TypeError):
        Order().add("milk", 1)
