"""Тести до задачі 10.2."""
import dataclasses

import pytest

from ch10_collections.money import Money


def test_add_returns_new_object():
    a, b = Money(100), Money(50)
    c = a.add(b)
    assert c == Money(150) and c is not a and a.amount == 100


def test_hashable():
    assert len({Money(1), Money(1), Money(2)}) == 2
    assert {Money(5): "x"}[Money(5)] == "x"


def test_frozen():
    with pytest.raises(dataclasses.FrozenInstanceError):
        Money(1).amount = 2


def test_validation():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(TypeError):
        Money("10")
    with pytest.raises(ValueError):
        Money(1, "")
    assert Money(0).amount == 0


def test_add_errors():
    with pytest.raises(ValueError):
        Money(1, "UAH").add(Money(1, "USD"))
    with pytest.raises(TypeError):
        Money(1).add(5)
