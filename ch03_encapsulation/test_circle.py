import math

import pytest

from ch03_encapsulation.circle import Circle


def test_area_value():
    assert Circle(2).area == pytest.approx(math.pi * 4)


def test_area_is_cached():
    c = Circle(2)
    c.area
    c.area
    c.area
    assert c.compute_count == 1


def test_cache_invalidated_after_radius_change():
    c = Circle(1)
    c.area
    c.radius = 3
    assert c.area == pytest.approx(math.pi * 9)
    assert c.compute_count == 2


def test_no_compute_before_access():
    assert Circle(5).compute_count == 0


def test_invalid_radius_raises():
    with pytest.raises(ValueError):
        Circle(0)
    with pytest.raises(ValueError):
        Circle(-1)
    c = Circle(1)
    with pytest.raises(ValueError):
        c.radius = "x"
    assert c.radius == 1
