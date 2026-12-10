import pytest
from ch06_polymorphism.characters import Warrior, Mage, Archer, battle


def test_warrior_and_archer():
    assert Warrior().attack() == 10
    assert Archer(dice=lambda: 0.9).attack() == 8
    assert Archer(dice=lambda: 0.0).attack() == 0


def test_mage_runs_out_of_mana():
    m = Mage(mana=10)
    assert [m.attack(), m.attack()] == [25, 2]


def test_battle_rounds():
    team = [Warrior(), Mage(), Archer(dice=lambda: 0.9)]
    assert battle(team, 100) == 3


def test_battle_zero_hp():
    assert battle([Warrior()], 0) == 0


def test_battle_errors():
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(RuntimeError):
        battle([Archer(dice=lambda: 0.0)], 10, max_rounds=5)
    with pytest.raises(ValueError):
        Mage(-1)
