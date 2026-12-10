"""Тести до задачі 11.6."""
import dataclasses

import pytest

from ch11_uml_solid.shapes_lsp import (
    BadRectangle,
    BadSquare,
    Rectangle,
    Shape,
    Square,
    bad_stretch,
    stretch,
    total_area,
)


def test_bad_design_breaks_lsp():
    assert bad_stretch(BadRectangle(1, 1)) == 20
    assert bad_stretch(BadSquare(3)) != 20  # LSP порушено


def test_stretch_gives_20():
    assert stretch(Rectangle(1, 1)).area() == 20
    assert stretch(Rectangle(10, 10)).area() == 20


def test_immutability():
    r = Rectangle(2, 3)
    r2 = r.with_width(7)
    assert (r.width, r2.width) == (2, 7)
    with pytest.raises(dataclasses.FrozenInstanceError):
        r.width = 10
    with pytest.raises(dataclasses.FrozenInstanceError):
        Square(2).side = 5


def test_square_is_shape_not_rectangle():
    assert isinstance(Square(2), Shape)
    assert not isinstance(Square(2), Rectangle)


def test_total_area_substitutable():
    assert total_area([Rectangle(2, 3), Square(2)]) == 10
    assert total_area([]) == 0


def test_invalid_dimensions():
    with pytest.raises(ValueError):
        Rectangle(0, 1)
    with pytest.raises(ValueError):
        Square(-1)
    with pytest.raises(TypeError):
        Rectangle("a", 1)
    with pytest.raises(ValueError):
        Rectangle(1, 1).with_height(-2)
