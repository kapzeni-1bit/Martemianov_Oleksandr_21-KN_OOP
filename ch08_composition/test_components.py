import pytest
from ch08_composition.components import (Attacker, Entity, Health, Mover, Orc, Rock,
                                         Tower, attack)


def test_composition_of_entities():
    assert all(Orc().has(k) for k in (Health, Mover, Attacker))
    assert Tower().has(Health) and Tower().has(Attacker) and not Tower().has(Mover)
    assert Rock().has(Health) and not Rock().has(Attacker)


def test_attack_reduces_health():
    orc, tower = Orc(), Tower()
    attack(tower, orc)
    assert orc.get(Health).hp == 75


def test_attack_without_attacker():
    with pytest.raises(TypeError):
        attack(Rock(), Orc())


def test_attack_without_health():
    with pytest.raises(TypeError):
        attack(Orc(), Entity(Mover(1)))


def test_health_floor_zero():
    rock = Rock()
    for _ in range(10):
        attack(Tower(), rock)
    assert rock.get(Health).hp == 0 and not rock.get(Health).alive


def test_duplicate_component_and_missing_get():
    with pytest.raises(ValueError):
        Entity(Health(1), Health(2))
    with pytest.raises(LookupError):
        Rock().get(Mover)


def test_invalid_values():
    with pytest.raises(ValueError):
        Health(0)
    with pytest.raises(ValueError):
        Attacker(-1)
