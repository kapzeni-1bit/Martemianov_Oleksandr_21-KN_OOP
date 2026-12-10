import pytest

from ch02_constructors.person import Person


def test_from_full_name():
    p = Person.from_full_name("Іван Коваль")
    assert (p.first_name, p.last_name) == ("Іван", "Коваль")
    assert p.full_name() == "Іван Коваль"


def test_initials():
    assert Person("Іван", "Коваль").initials() == "І.К."
    assert Person("олена", "шевченко").initials() == "О.Ш."


def test_extra_spaces():
    assert Person.from_full_name("  Олег   Бондар ").full_name() == "Олег Бондар"


@pytest.mark.parametrize("s", ["", "Іван", "Іван Петрович Коваль"])
def test_bad_full_name(s):
    with pytest.raises(ValueError):
        Person.from_full_name(s)


def test_invalid_constructor():
    with pytest.raises(ValueError):
        Person("", "Коваль")
    with pytest.raises(TypeError):
        Person("Іван", None)
