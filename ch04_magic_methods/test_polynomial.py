import pytest
from ch04_magic_methods.polynomial import Polynomial


def test_str_and_degree():
    p = Polynomial([1, 0, 2])
    assert str(p) == "1 + 2x^2"
    assert p.degree == 2
    assert str(Polynomial([0, 1])) == "x"
    assert str(Polynomial([1, -1, -3])) == "1 - x - 3x^2"
    assert str(Polynomial([0])) == "0"
    assert Polynomial([1, 2, 0, 0]).degree == 1


def test_add_mul():
    p, q = Polynomial([1, 2]), Polynomial([0, 1, 3])
    assert p + q == Polynomial([1, 3, 3])
    assert p * q == Polynomial([0, 1, 5, 6])
    assert p == Polynomial([1, 2])  # не змінено
    assert p + 1 == Polynomial([2, 2]) == 1 + p


def test_call():
    p = Polynomial([1, 0, 2])
    assert p(0) == 1
    assert p(3) == 19
    assert Polynomial([5])(100) == 5


def test_repr():
    assert repr(Polynomial([1, 2])) == "Polynomial([1, 2])"


def test_invalid():
    with pytest.raises(ValueError):
        Polynomial([])
    with pytest.raises(ValueError):
        Polynomial(["a"])
    with pytest.raises(ValueError):
        Polynomial(5)


def test_not_implemented():
    p = Polynomial([1])
    assert p.__add__("x") is NotImplemented
    assert p.__mul__("x") is NotImplemented
    assert p != "x"
