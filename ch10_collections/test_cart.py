"""Тести до задачі 10.3."""
import pytest

from ch10_collections.cart import Cart, mutable_default_error


def test_total():
    c = Cart()
    c.add("a", 10, 2)
    c.add("b", 5.5)
    assert c.total() == 25.5


def test_empty_cart_and_independence():
    c1, c2 = Cart(), Cart()
    assert c1.total() == 0
    c1.add("a", 1)
    assert c2.items == [] and c1.items is not c2.items


def test_invalid_input():
    c = Cart()
    with pytest.raises(ValueError):
        c.add("a", -1)
    with pytest.raises(ValueError):
        c.add("a", 1, 0)
    with pytest.raises(ValueError):
        c.add("", 1)


def test_mutable_default_forbidden():
    err = mutable_default_error()
    assert isinstance(err, ValueError) and "mutable default" in str(err)
