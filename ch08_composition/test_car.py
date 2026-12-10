import pytest
from ch08_composition.car import Car


def test_drive_updates_mileage():
    c = Car(100)
    c.start()
    c.drive(10)
    c.drive(5.5)
    assert c.mileage == 15.5


def test_drive_without_start_raises():
    with pytest.raises(RuntimeError):
        Car(100).drive(5)


def test_stop_then_drive_raises():
    c = Car(100)
    c.start()
    c.stop()
    assert not c.engine_running
    with pytest.raises(RuntimeError):
        c.drive(1)


@pytest.mark.parametrize("km", [0, -3, "x"])
def test_invalid_km(km):
    c = Car(100)
    c.start()
    with pytest.raises(ValueError):
        c.drive(km)


def test_invalid_power():
    with pytest.raises(ValueError):
        Car(0)


def test_engine_not_exposed():
    c = Car(100)
    assert not hasattr(c, "engine")
    assert c.engine_power == 100
