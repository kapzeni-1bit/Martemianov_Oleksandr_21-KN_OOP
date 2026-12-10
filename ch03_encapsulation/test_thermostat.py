import pytest

from ch03_encapsulation.thermostat import Thermostat


def test_target_within_range():
    t = Thermostat(10, 30, 22)
    assert t.target == 22


def test_target_clamped_above_and_below():
    t = Thermostat(10, 30, 22)
    t.target = 100
    assert t.target == 30
    t.target = -5
    assert t.target == 10


def test_boundaries_kept():
    t = Thermostat(10, 30)
    t.target = 10
    assert t.target == 10
    t.target = 30
    assert t.target == 30


def test_heating_needed():
    t = Thermostat(10, 30, 22)
    assert t.heating_needed(18) is True
    assert t.heating_needed(22) is False
    assert t.heating_needed(25) is False


def test_invalid_range_raises():
    with pytest.raises(ValueError):
        Thermostat(30, 10)
