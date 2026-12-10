import pytest
from ch07_abstraction.vehicles import Vehicle, Car, Bicycle, Plane


def test_vehicle_abstract():
    with pytest.raises(TypeError):
        Vehicle()


@pytest.mark.parametrize("cls,speed", [(Car, 120), (Bicycle, 25), (Plane, 900)])
def test_speeds(cls, speed):
    v = cls()
    assert v.max_speed == speed
    assert v.travel_time(speed) == 1


def test_zero_distance():
    assert Car().travel_time(0) == 0


def test_negative_distance():
    with pytest.raises(ValueError):
        Plane().travel_time(-1)
