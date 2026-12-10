import pytest

from ch03_encapsulation.rectangle import Rectangle


def test_area_and_perimeter():
    r = Rectangle(3, 4)
    assert r.area == 12
    assert r.perimeter == 14


def test_change_side_updates_computed():
    r = Rectangle(3, 4)
    r.width = 10
    assert r.area == 40


def test_zero_and_negative_raise():
    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(ValueError):
        Rectangle(5, -1)
    r = Rectangle(1, 1)
    with pytest.raises(ValueError):
        r.height = 0


def test_non_number_raises():
    with pytest.raises(ValueError):
        Rectangle("3", 4)


def test_area_read_only():
    with pytest.raises(AttributeError):
        Rectangle(1, 1).area = 5
