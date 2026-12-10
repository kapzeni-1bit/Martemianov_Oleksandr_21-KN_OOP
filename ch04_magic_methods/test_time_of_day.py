import pytest
from ch04_magic_methods.time_of_day import Time


def test_normalization_and_str():
    t = Time(1, 70, 125)
    assert (t.hours, t.minutes, t.seconds) == (2, 12, 5)
    assert str(t) == "02:12:05"
    assert str(Time()) == "00:00:00"
    assert repr(Time(1, 2, 3)) == "Time(1, 2, 3)"


def test_add_sub():
    a, b = Time(1, 30, 0), Time(0, 45, 30)
    assert a + b == Time(2, 15, 30)
    assert a - b == Time(0, 44, 30)
    assert str(b - a) == "00:00:00"  # не нижче 0
    assert a == Time(1, 30, 0)  # операнди не змінені


def test_compare_hash():
    assert Time(0, 59, 60) == Time(1)
    assert Time(0, 1) < Time(0, 2) and Time(1) >= Time(0, 60)
    assert hash(Time(0, 0, 3600)) == hash(Time(1))
    assert len({Time(1), Time(0, 60), Time(2)}) == 2


def test_invalid():
    with pytest.raises(ValueError):
        Time(-1)
    with pytest.raises(ValueError):
        Time(1.5)
    with pytest.raises(ValueError):
        Time("1")


def test_not_implemented():
    t = Time(1)
    assert t.__add__(5) is NotImplemented
    assert t.__eq__(5) is NotImplemented
    with pytest.raises(TypeError):
        t - 5
