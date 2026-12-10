import pytest

from ch01_classes.car import Car


def test_refuel_capped_by_tank():
    c = Car("A", 50, 10)
    c.refuel(30)
    c.refuel(40)
    assert c.fuel == 50


def test_drive_limited_by_fuel():
    c = Car("A", 50, 10, fuel=5)
    assert c.range_left() == 50
    assert c.drive(20) == 20
    assert c.fuel == 3
    assert c.drive(100) == 30
    assert c.fuel == 0
    assert c.drive(10) == 0


def test_independence_and_invalid():
    a, b = Car("A", 50, 10, 10), Car("B", 50, 10)
    a.drive(50)
    assert b.fuel == 0
    assert a.fuel == 5
    with pytest.raises(ValueError):
        a.drive(-1)
    with pytest.raises(ValueError):
        a.refuel(-1)
    with pytest.raises(ValueError):
        Car("C", 0, 10)
