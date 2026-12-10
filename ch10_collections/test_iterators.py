"""Тести до задачі 10.4."""
import pytest

from ch10_collections.iterators import Fibonacci, Countdown


def test_fibonacci_values():
    assert list(Fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8]
    assert list(Fibonacci(0)) == []


def test_fibonacci_exhausted():
    f = Fibonacci(3)
    assert list(f) == [0, 1, 1]
    assert list(f) == []
    with pytest.raises(StopIteration):
        next(f)


def test_countdown_repeatable():
    c = Countdown(3)
    assert list(c) == [3, 2, 1]
    assert list(c) == [3, 2, 1]
    assert list(Countdown(0)) == []


def test_invalid():
    with pytest.raises(ValueError):
        Fibonacci(-1)
    with pytest.raises(ValueError):
        Countdown(-1)
