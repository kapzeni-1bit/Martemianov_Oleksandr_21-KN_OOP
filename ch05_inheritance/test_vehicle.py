import pytest
from ch05_inheritance.vehicle import Bike, Car, Truck, Vehicle


def test_wheels():
    assert Car("A", 100).wheels() == 4
    assert Bike("B", 20).wheels() == 2
    assert Truck("C", 80, 10).wheels() == 6
    assert Vehicle("D", 0).wheels() == 0


def test_describe_extends_super():
    assert "Toyota" in Car("Toyota", 180).describe()
    d = Truck("MAN", 90, 20).describe()
    assert d.startswith("Вантажівка: MAN") and "20 т" in d


def test_isinstance_and_zero_speed():
    t = Truck("MAN", 0, 0)
    assert isinstance(t, Vehicle) and not isinstance(t, Car)


def test_invalid_data():
    with pytest.raises(ValueError):
        Car("", 10)
    with pytest.raises(ValueError):
        Bike("B", -1)
    with pytest.raises(ValueError):
        Truck("C", 10, -5)
