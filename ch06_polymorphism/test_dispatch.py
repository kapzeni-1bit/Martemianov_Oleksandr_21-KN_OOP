import pytest
from ch06_polymorphism.dispatch import describe, Calculator


def test_describe_types():
    assert describe(5) == "ціле число 5"
    assert describe(2.5) == "дробове число 2.50"
    assert describe("abc") == "рядок довжини 3"
    assert describe([1, 2]) == "список з 2 елементів"
    assert describe({"b": 1, "a": 2}) == "словник з ключами ['a', 'b']"


def test_describe_default():
    assert describe(None) == "об'єкт типу NoneType"
    assert describe((1, 2)) == "об'єкт типу tuple"


def test_calculator_numbers_and_strings():
    c = Calculator()
    assert c.add(1, 2, 3.5) == 6.5
    assert c.add("a", "b") == "ab"
    assert c.add(7) == 7


def test_calculator_errors():
    c = Calculator()
    with pytest.raises(TypeError):
        c.add(1, "a")
    with pytest.raises(ValueError):
        c.add()
