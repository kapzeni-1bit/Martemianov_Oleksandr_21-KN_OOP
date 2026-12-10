import pytest
from collections.abc import Sequence
from ch07_abstraction.countdown import Countdown


def test_basic():
    c = Countdown(3)
    assert isinstance(c, Sequence)
    assert list(c) == [3, 2, 1] and len(c) == 3
    assert c[-1] == 1


def test_free_methods():
    c = Countdown(5)
    assert 4 in c and 9 not in c
    assert c.index(2) == 3 and c.count(5) == 1
    assert list(reversed(c)) == [1, 2, 3, 4, 5]


def test_empty():
    assert list(Countdown(0)) == []


def test_errors():
    with pytest.raises(IndexError):
        Countdown(2)[2]
    with pytest.raises(ValueError):
        Countdown(-1)
