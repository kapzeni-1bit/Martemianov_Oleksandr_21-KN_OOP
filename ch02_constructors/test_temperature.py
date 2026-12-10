import pytest

from ch02_constructors.temperature import Temperature


def test_from_fahrenheit_and_back():
    t = Temperature.from_fahrenheit(212)
    assert t.celsius == pytest.approx(100)
    assert t.to_fahrenheit() == pytest.approx(212)


def test_from_kelvin_boundary():
    assert Temperature.from_kelvin(0).celsius == pytest.approx(-273.15)
    assert Temperature(0).to_fahrenheit() == 32


def test_is_valid():
    assert Temperature.is_valid(-273.15)
    assert Temperature.is_valid(25)
    assert not Temperature.is_valid(-273.16)
    assert not Temperature.is_valid("10")


def test_invalid_creation():
    with pytest.raises(ValueError):
        Temperature(-300)
    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1)
    with pytest.raises(ValueError):
        Temperature("hot")
