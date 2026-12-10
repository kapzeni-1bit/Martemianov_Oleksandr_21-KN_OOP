import pytest
from ch05_inheritance.shape import Rectangle, Shape, Square


def test_areas():
    assert Rectangle(3, 4).area() == 12
    assert Square(5).area() == 25


def test_square_uses_rectangle_ctor():
    s = Square(4)
    assert s.width == s.height == s.side == 4


def test_isinstance_chain():
    s = Square(2)
    assert isinstance(s, Rectangle) and isinstance(s, Shape)
    assert not isinstance(Rectangle(1, 2), Square)


def test_invalid():
    with pytest.raises(ValueError):
        Square(0)
    with pytest.raises(ValueError):
        Rectangle(-1, 2)
    with pytest.raises(NotImplementedError):
        Shape().area()
