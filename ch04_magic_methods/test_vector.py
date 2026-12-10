import pytest
from ch04_magic_methods.vector import Vector


def test_arithmetic_and_immutability():
    a, b = Vector(1, 2), Vector(3, 4)
    assert a + b == Vector(4, 6)
    assert b - a == Vector(2, 2)
    assert a * 3 == Vector(3, 6) == 3 * a
    assert -a == Vector(-1, -2)
    assert a == Vector(1, 2) and b == Vector(3, 4)


def test_abs_dot_zero():
    assert abs(Vector(3, 4)) == 5
    assert abs(Vector(0, 0)) == 0
    assert Vector(1, 2).dot(Vector(3, 4)) == 11
    assert Vector(1, 0).dot(Vector(0, 1)) == 0


def test_str_repr():
    v = Vector(1, 2)
    assert str(v) == "(1, 2)"
    assert repr(v) == "Vector(1, 2)"


def test_invalid():
    with pytest.raises(ValueError):
        Vector("a", 1)
    with pytest.raises(ValueError):
        Vector(1, None)
    with pytest.raises(ValueError):
        Vector(1, 2).dot(5)


def test_not_implemented():
    v = Vector(1, 2)
    assert v.__add__(5) is NotImplemented
    assert v.__mul__("x") is NotImplemented
    assert v.__eq__(5) is NotImplemented
    assert v != 5
    with pytest.raises(TypeError):
        v + 5
