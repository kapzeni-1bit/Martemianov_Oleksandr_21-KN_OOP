import math

import pytest

from ch13_patterns.factory import Shape, ShapeFactory


def test_builtin_shapes():
    assert ShapeFactory.create("circle", 1).area() == pytest.approx(math.pi)
    assert ShapeFactory.create("rect", 2, 3).area() == 6
    assert ShapeFactory.create("square", 4).area() == 16


def test_unknown_kind():
    with pytest.raises(ValueError):
        ShapeFactory.create("hexagon", 1)


def test_invalid_dimensions():
    with pytest.raises(ValueError):
        ShapeFactory.create("circle", 0)
    with pytest.raises(ValueError):
        ShapeFactory.create("rect", -1, 2)


def test_register_new_kind_without_changing_factory():
    class Triangle(Shape):
        def __init__(self, b, h):
            self.b, self.h = b, h

        def area(self):
            return self.b * self.h / 2

    ShapeFactory.register("triangle", Triangle)
    try:
        assert ShapeFactory.create("triangle", 4, 3).area() == 6
    finally:
        ShapeFactory.unregister("triangle")
    with pytest.raises(ValueError):
        ShapeFactory.create("triangle", 4, 3)


def test_register_non_callable():
    with pytest.raises(TypeError):
        ShapeFactory.register("bad", 5)
