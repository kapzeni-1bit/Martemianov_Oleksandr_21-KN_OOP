import pytest

from ch02_constructors.money import Money


def test_str_format():
    assert str(Money(1250)) == "12.50 грн"
    assert str(Money(5)) == "0.05 грн"
    assert str(Money(0)) == "0.00 грн"


def test_from_float_and_string():
    assert Money.from_float(12.5).kopecks == 1250
    assert Money.from_float(0.29).kopecks == 29
    assert Money.from_string("12.50").kopecks == 1250
    assert Money.from_string("7").kopecks == 700
    assert Money.from_string("12.50") == Money(1250)


def test_to_float():
    assert Money(1250).to_float() == 12.5


def test_invalid():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(TypeError):
        Money(1.5)
    with pytest.raises(ValueError):
        Money.from_string("abc")
    with pytest.raises(ValueError):
        Money.from_string("nan")
    with pytest.raises(TypeError):
        Money.from_float("1")
