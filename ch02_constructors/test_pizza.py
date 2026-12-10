import pytest

from ch02_constructors.pizza import Pizza


def test_default_price():
    assert Pizza().size == 30
    assert Pizza().price() == 120


def test_chaining_and_price():
    p = Pizza(40).add("сир").add("гриби")
    assert p.toppings == ["сир", "гриби"]
    assert p.price() == 180 + 20


def test_no_shared_toppings():
    a, b = Pizza(), Pizza()
    a.add("сир")
    assert b.toppings == []
    shared = ["х"]
    c = Pizza(30, shared)
    c.add("у")
    assert shared == ["х"]


def test_invalid():
    with pytest.raises(ValueError):
        Pizza(10)
    with pytest.raises(ValueError):
        Pizza().add("")
    with pytest.raises(ValueError):
        Pizza().add(5)
