import pytest

from ch03_encapsulation.temperature import Temperature


def test_celsius_to_fahrenheit():
    assert Temperature(100).fahrenheit == 212


def test_set_fahrenheit_updates_celsius():
    t = Temperature()
    t.fahrenheit = 32
    assert t.celsius == 0
    t.fahrenheit = 212
    assert t.celsius == pytest.approx(100)


def test_absolute_zero_boundary_allowed():
    t = Temperature(-273.15)
    assert t.celsius == -273.15


def test_below_absolute_zero_raises():
    t = Temperature(20)
    with pytest.raises(ValueError):
        t.celsius = -273.16
    with pytest.raises(ValueError):
        t.fahrenheit = -500
    assert t.celsius == 20
