import pytest

from ch03_encapsulation.person import Person


def test_name_is_stripped():
    assert Person("  Ivan  ", 20).name == "Ivan"


def test_empty_name_raises():
    with pytest.raises(ValueError):
        Person("   ", 20)
    p = Person("Ivan", 20)
    with pytest.raises(ValueError):
        p.name = ""


def test_age_boundaries():
    assert Person("A", 0).age == 0
    assert Person("A", 150).age == 150


def test_invalid_age_raises():
    with pytest.raises(ValueError):
        Person("A", -1)
    with pytest.raises(ValueError):
        Person("A", 151)
    with pytest.raises(ValueError):
        Person("A", "20")


def test_is_adult_boundary_and_read_only():
    assert Person("A", 17).is_adult is False
    assert Person("A", 18).is_adult is True
    with pytest.raises(AttributeError):
        Person("A", 18).is_adult = False
