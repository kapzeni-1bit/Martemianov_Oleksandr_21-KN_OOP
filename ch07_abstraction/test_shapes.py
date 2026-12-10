import math
import pytest
from ch07_abstraction.shapes import Shape, Rect, Circle


def test_shape_abstract():
    with pytest.raises(TypeError):
        Shape()


def test_rect():
    r = Rect(3, 4)
    assert r.area() == 12 and r.perimeter() == 14
    assert "Rect" in r.describe()


def test_circle():
    c = Circle(1)
    assert c.area() == pytest.approx(math.pi)
    assert c.perimeter() == pytest.approx(2 * math.pi)


@pytest.mark.parametrize("bad", [0, -1])
def test_invalid(bad):
    with pytest.raises(ValueError):
        Rect(bad, 1)
    with pytest.raises(ValueError):
        Circle(bad)
