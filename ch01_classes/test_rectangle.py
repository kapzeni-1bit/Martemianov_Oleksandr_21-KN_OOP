import pytest

from ch01_classes.rectangle import Rectangle


def test_area_perimeter():
    r = Rectangle(2, 3)
    assert r.area() == 6
    assert r.perimeter() == 10


def test_is_square_and_independence():
    a, b = Rectangle(4, 4), Rectangle(4, 5)
    assert a.is_square()
    assert not b.is_square()
    assert a.area() != b.area()


@pytest.mark.parametrize("w,h", [(0, 1), (1, 0), (-1, 2)])
def test_invalid(w, h):
    with pytest.raises(ValueError):
        Rectangle(w, h)
