import pytest

from ch03_encapsulation.inventory import Inventory


def test_add_and_quantity():
    inv = Inventory()
    inv.add("apple", 5)
    inv.add("apple", 3)
    assert inv.quantity("apple") == 8
    assert inv.quantity("pear") == 0


def test_remove_boundary():
    inv = Inventory()
    inv.add("apple", 5)
    inv.remove("apple", 5)
    assert inv.quantity("apple") == 0
    assert inv.items() == {}


def test_remove_more_than_have_raises():
    inv = Inventory()
    inv.add("apple", 5)
    with pytest.raises(ValueError):
        inv.remove("apple", 6)
    with pytest.raises(ValueError):
        inv.remove("pear", 1)
    assert inv.quantity("apple") == 5


def test_invalid_qty_and_name_raise():
    inv = Inventory()
    with pytest.raises(ValueError):
        inv.add("apple", 0)
    with pytest.raises(ValueError):
        inv.add("apple", -2)
    with pytest.raises(ValueError):
        inv.add("", 1)


def test_items_returns_copy():
    inv = Inventory()
    inv.add("apple", 5)
    items = inv.items()
    items["apple"] = 999
    items["hack"] = 1
    assert inv.items() == {"apple": 5}
