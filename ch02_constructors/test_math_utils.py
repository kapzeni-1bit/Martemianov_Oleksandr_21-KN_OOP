import pytest

from ch02_constructors.math_utils import MathUtils


def test_gcd():
    assert MathUtils.gcd(48, 18) == 6
    assert MathUtils.gcd(0, 5) == 5
    assert MathUtils.gcd(0, 0) == 0
    assert MathUtils.gcd(-12, 18) == 6


def test_is_prime():
    assert MathUtils.is_prime(2)
    assert MathUtils.is_prime(97)
    assert not MathUtils.is_prime(1)
    assert not MathUtils.is_prime(0)
    assert not MathUtils.is_prime(-7)
    assert not MathUtils.is_prime(91)


def test_factorial():
    assert MathUtils.factorial(0) == 1
    assert MathUtils.factorial(5) == 120
    with pytest.raises(ValueError):
        MathUtils.factorial(-1)


def test_fibonacci():
    assert MathUtils.fibonacci(0) == 0
    assert MathUtils.fibonacci(1) == 1
    assert MathUtils.fibonacci(10) == 55
    with pytest.raises(ValueError):
        MathUtils.fibonacci(-1)


def test_type_errors():
    with pytest.raises(TypeError):
        MathUtils.gcd(1.5, 2)
    with pytest.raises(TypeError):
        MathUtils.is_prime("7")
    with pytest.raises(TypeError):
        MathUtils.factorial(True)
