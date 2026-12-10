"""Тести до задачі 10.6."""
import pytest

from ch10_collections.sorted_list import SortedList


def test_always_sorted():
    s = SortedList([5, 1, 3])
    s.add(2)
    s.add(9)
    assert list(s) == [1, 2, 3, 5, 9]
    assert s[0] == 1 and s[-1] == 9 and len(s) == 5


def test_contains_and_repr():
    s = SortedList([1, 3])
    assert 3 in s and 2 not in s and 99 not in s
    assert repr(s) == "SortedList([1, 3])"
    assert 1 not in SortedList()


def test_remove():
    s = SortedList([1, 2, 3])
    s.remove(2)
    assert list(s) == [1, 3]
    with pytest.raises(ValueError):
        s.remove(2)
    with pytest.raises(ValueError):
        s.remove(100)


def test_index_errors_and_slice():
    s = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        s[10]
    assert list(s[1:]) == [2, 3]
