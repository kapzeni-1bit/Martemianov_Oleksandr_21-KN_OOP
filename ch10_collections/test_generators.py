"""Тести до задачі 10.5."""
import pytest

from ch10_collections.generators import chunks, windows, take, primes


def test_chunks():
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(chunks([], 3)) == []


def test_windows():
    assert list(windows([1, 2, 3, 4], 2)) == [[1, 2], [2, 3], [3, 4]]
    assert list(windows([1], 2)) == []


def test_take_and_primes():
    assert list(take(primes(), 8)) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert list(take([1, 2], 5)) == [1, 2]
    assert list(take(primes(), 0)) == []


def test_laziness():
    consumed = []

    def source():
        for i in range(10):
            consumed.append(i)
            yield i

    gen = windows(list(range(5)), 2)
    assert consumed == []
    it = take(source(), 3)
    assert consumed == []
    assert list(it) == [0, 1, 2]
    assert consumed == [0, 1, 2]
    assert next(gen) == [0, 1]


def test_invalid():
    with pytest.raises(ValueError):
        list(chunks([1], 0))
    with pytest.raises(ValueError):
        list(windows([1], 0))
    with pytest.raises(ValueError):
        take([1], -1)
