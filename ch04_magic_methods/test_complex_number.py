import pytest
from ch04_magic_methods.complex_number import Complex


def test_arithmetic():
    a, b = Complex(1, 2), Complex(3, -1)
    assert a + b == Complex(4, 1)
    assert a - b == Complex(-2, 3)
    assert a * b == Complex(5, 5)
    assert a == Complex(1, 2)


def test_real_operands():
    c = Complex(1, 2)
    assert c + 2 == Complex(3, 2) == 2 + c
    assert c * 2 == Complex(2, 4) == 2 * c
    assert 5 - c == Complex(4, -2)
    assert Complex(2, 0) == 2


def test_abs_conjugate_str():
    c = Complex(3, 4)
    assert abs(c) == 5
    assert c.conjugate() == Complex(3, -4)
    assert str(c) == "3 + 4i"
    assert str(c.conjugate()) == "3 - 4i"
    assert repr(c) == "Complex(3, 4)"


def test_invalid():
    with pytest.raises(ValueError):
        Complex("1", 2)
    with pytest.raises(ValueError):
        Complex(1, None)


def test_not_implemented():
    c = Complex(1, 1)
    assert c.__add__("x") is NotImplemented
    assert c.__eq__("x") is NotImplemented
    with pytest.raises(TypeError):
        c * "x"
