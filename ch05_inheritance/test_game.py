import pytest
from ch05_inheritance.game import Armor, Inventory, Item, Potion, Weapon


def make_inventory():
    inv = Inventory()
    inv.add(Weapon("Меч", 5, 30))
    inv.add(Weapon("Лук", 2, 20))
    inv.add(Potion("Зілля", 0.5, 50))
    inv.add(Armor("Щит", 8, 15))
    return inv


def test_total_weight():
    assert make_inventory().total_weight() == 15.5
    assert Inventory().total_weight() == 0


def test_of_type():
    inv = make_inventory()
    assert len(inv.of_type(Weapon)) == 2
    assert len(inv.of_type(Potion)) == 1
    assert len(inv.of_type(Item)) == 4


def test_strongest_weapon():
    assert make_inventory().strongest_weapon().name == "Меч"
    assert Inventory().strongest_weapon() is None


def test_isinstance():
    assert isinstance(Weapon("A", 1, 1), Item)
    assert not isinstance(Potion("P", 1, 1), Weapon)


def test_invalid():
    with pytest.raises(ValueError):
        Item("", 1)
    with pytest.raises(ValueError):
        Weapon("A", -1, 1)
    with pytest.raises(ValueError):
        Armor("A", 1, -1)
    with pytest.raises(TypeError):
        Inventory().add("не предмет")
