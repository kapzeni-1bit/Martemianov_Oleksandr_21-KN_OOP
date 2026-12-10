import pytest
from ch04_magic_methods.fraction import Fraction


def test_reduction_and_sign():
    f = Fraction(2, 4)
    assert (f.num, f.den) == (1, 2)
    g = Fraction(1, -2)
    assert (g.num, g.den) == (-1, 2)
    assert Fraction(0, 5) == Fraction(0, 1)


def test_arithmetic():
    a, b = Fraction(1, 2), Fraction(1, 3)
    assert a + b == Fraction(5, 6)
    assert a - b == Fraction(1, 6)
    assert a * b == Fraction(1, 6)
    assert a / b == Fraction(3, 2)
    assert a + 1 == Fraction(3, 2) == 1 + a
    assert a == Fraction(1, 2) and b == Fraction(1, 3)


def test_comparisons_and_float():
    a, b = Fraction(1, 3), Fraction(1, 2)
    assert a < b and a <= b and b > a and b >= a and a != b
    assert float(b) == 0.5
    assert sorted([b, a]) == [a, b]
    assert hash(Fraction(1, 2)) == hash(Fraction(2, 4))


def test_str_repr():
    assert str(Fraction(3, 6)) == "1/2"
    assert str(Fraction(4, 2)) == "2"
    assert repr(Fraction(1, 2)) == "Fraction(1, 2)"


def test_invalid():
    with pytest.raises(ValueError):
        Fraction(1, 0)
    with pytest.raises(ValueError):
        Fraction(1.5, 2)
    with pytest.raises(ValueError):
        Fraction(1, 2) / Fraction(0, 1)


def test_not_implemented():
    f = Fraction(1, 2)
    assert f.__add__("x") is NotImplemented
    assert f.__lt__("x") is NotImplemented
    assert f != "x"
    with pytest.raises(TypeError):
        f + "x"
