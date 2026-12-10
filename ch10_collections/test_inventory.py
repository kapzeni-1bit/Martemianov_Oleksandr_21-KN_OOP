"""Тести до задачі 10.10."""
import pytest

from ch10_collections.inventory import Inventory


def test_validation():
    inv = Inventory()
    with pytest.raises(ValueError):
        inv["a"] = -1
    with pytest.raises(TypeError):
        inv["a"] = 1.5
    with pytest.raises(TypeError):
        inv["a"] = True
    inv["a"] = 0
    assert inv["a"] == 0


def test_free_methods():
    inv = Inventory({"a": 2, "b": 3})
    inv.update(c=5)
    assert inv.get("z", 0) == 0
    assert inv.pop("a") == 2
    assert dict(inv.items()) == {"b": 3, "c": 5}
    assert inv == {"b": 3, "c": 5}
    with pytest.raises(ValueError):
        inv.update(d=-5)


def test_total_and_len():
    inv = Inventory(a=2, b=3)
    assert inv.total() == 5 and len(inv) == 2
    assert Inventory().total() == 0
    del inv["a"]
    assert "a" not in inv
    with pytest.raises(KeyError):
        inv["a"]
