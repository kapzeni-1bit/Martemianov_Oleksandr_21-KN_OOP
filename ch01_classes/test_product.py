import pytest

from ch01_classes.product import Product


def test_final_price_and_total():
    p = Product("X", 200, 10)
    assert p.final_price() == 180
    assert p.total(3) == 540
    assert p.total(0) == 0


def test_default_discount_and_set():
    p = Product("X", 100)
    assert p.final_price() == 100
    p.set_discount(100)
    assert p.final_price() == 0


@pytest.mark.parametrize("d", [-1, 101])
def test_invalid_discount(d):
    p = Product("X", 100)
    with pytest.raises(ValueError):
        p.set_discount(d)
    with pytest.raises(ValueError):
        Product("X", 100, d)


def test_independence_and_invalid_qty():
    a, b = Product("A", 100), Product("B", 100)
    a.set_discount(50)
    assert b.final_price() == 100
    with pytest.raises(ValueError):
        a.total(-1)
