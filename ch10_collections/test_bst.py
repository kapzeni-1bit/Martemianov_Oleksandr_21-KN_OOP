"""Тести до задачі 10.7."""
import types

import pytest

from ch10_collections.bst import BST


def test_inorder_and_len():
    t = BST([5, 3, 8, 1, 4, 3])
    assert list(t) == [1, 3, 4, 5, 8]
    assert len(t) == 5
    assert isinstance(iter(t), types.GeneratorType)


def test_contains_min_max_height():
    t = BST([5, 3, 8, 1])
    assert 8 in t and 7 not in t
    assert t.min() == 1 and t.max() == 8
    assert t.height() == 3


def test_empty():
    t = BST()
    assert len(t) == 0 and t.height() == 0 and list(t) == []
    assert 1 not in t
    with pytest.raises(ValueError):
        t.min()
    with pytest.raises(ValueError):
        t.max()


def test_degenerate_height():
    assert BST([1, 2, 3, 4]).height() == 4
