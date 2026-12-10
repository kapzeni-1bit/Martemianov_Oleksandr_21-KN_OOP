import math
import pytest
from ch06_polymorphism.shapes import (Circle, Rectangle, Triangle, total_area,
                                      largest, sort_by_area)


def test_areas_and_perimeters():
    assert Circle(1).area() == pytest.approx(math.pi)
    assert Rectangle(2, 3).perimeter() == 10
    assert Triangle(3, 4, 5).area() == pytest.approx(6)


def test_total_largest_sort():
    shapes = [Rectangle(2, 3), Circle(1), Triangle(3, 4, 5)]
    assert total_area(shapes) == pytest.approx(6 + math.pi + 6)
    assert isinstance(largest(shapes), Rectangle) or isinstance(largest(shapes), Triangle)
    assert sort_by_area(shapes)[0].area() == pytest.approx(math.pi)
    assert sort_by_area(shapes, reverse=True)[-1].area() == pytest.approx(math.pi)


def test_empty():
    assert total_area([]) == 0
    with pytest.raises(ValueError):
        largest([])


@pytest.mark.parametrize("make", [lambda: Circle(0), lambda: Rectangle(-1, 2),
                                  lambda: Triangle(1, 2, 3), lambda: Triangle(0, 1, 1)])
def test_invalid(make):
    with pytest.raises(ValueError):
        make()
