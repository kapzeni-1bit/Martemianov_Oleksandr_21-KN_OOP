import pytest

from ch09_exceptions.interval import Interval, InvariantError


def test_valid_operations():
    iv = Interval(1, 5)
    iv.shift(2)
    assert (iv.lo, iv.hi) == (3, 7)
    iv.widen(1)
    assert (iv.lo, iv.hi) == (2, 8)
    iv.set_lo(8)  # межа: lo == hi
    assert (iv.lo, iv.hi) == (8, 8)


def test_constructor_invariant():
    with pytest.raises(InvariantError) as info:
        Interval(5, 1)
    assert (info.value.lo, info.value.hi) == (5, 1)


def test_set_lo_violation_keeps_state():
    iv = Interval(1, 5)
    with pytest.raises(InvariantError):
        iv.set_lo(10)
    assert (iv.lo, iv.hi) == (1, 5)


def test_widen_negative_violation_keeps_state():
    iv = Interval(1, 5)
    with pytest.raises(InvariantError):
        iv.widen(-3)
    assert (iv.lo, iv.hi) == (1, 5)


def test_shift_preserves_invariant():
    iv = Interval(0, 0)
    iv.shift(-10)
    assert (iv.lo, iv.hi) == (-10, -10)
