import pytest
from ch04_magic_methods.matrix import Matrix


def test_add_scalar_and_getitem():
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[1, 1], [1, 1]])
    assert a + b == Matrix([[2, 3], [4, 5]])
    assert a * 2 == Matrix([[2, 4], [6, 8]]) == 2 * a
    assert a[1, 0] == 3
    assert a[0] == [1, 2]
    assert a == Matrix([[1, 2], [3, 4]])  # a не змінено


def test_matrix_product():
    a = Matrix([[1, 2, 3]])
    b = Matrix([[1], [2], [3]])
    assert a * b == Matrix([[14]])
    assert (b * a).shape == (3, 3)


def test_str_repr():
    a = Matrix([[1, 2], [3, 4]])
    assert str(a) == "1 2\n3 4"
    assert repr(a) == "Matrix([[1, 2], [3, 4]])"


def test_invalid():
    with pytest.raises(ValueError):
        Matrix([])
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3]])
    with pytest.raises(ValueError):
        Matrix([["a"]])
    with pytest.raises(ValueError):
        Matrix([[1, 2]]) + Matrix([[1], [2]])
    with pytest.raises(ValueError):
        Matrix([[1, 2]]) * Matrix([[1, 2]])


def test_not_implemented():
    a = Matrix([[1]])
    assert a.__add__(1) is NotImplemented
    assert a.__mul__("x") is NotImplemented
    assert a != 5
    with pytest.raises(IndexError):
        a[5, 5]
