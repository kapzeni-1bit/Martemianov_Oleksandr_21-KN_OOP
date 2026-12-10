import pytest
from ch04_magic_methods.bag import Bag


def test_counts_len_contains():
    b = Bag(["a", "b", "a"])
    assert b["a"] == 2 and b["b"] == 1 and b["zzz"] == 0
    assert len(b) == 3
    assert "a" in b and "zzz" not in b
    assert sorted(b) == ["a", "a", "b"]


def test_setitem():
    b = Bag()
    b["x"] = 3
    assert b["x"] == 3 and len(b) == 3
    b["x"] = 0
    assert "x" not in b and len(b) == 0


def test_add_eq():
    a, b = Bag(["a", "b"]), Bag(["a", "c"])
    c = a + b
    assert c["a"] == 2 and c["b"] == 1 and c["c"] == 1
    assert a == Bag(["b", "a"])
    assert len(a) == 2 and len(b) == 2  # операнди не змінені
    assert a != b


def test_str_repr_empty():
    assert str(Bag()) == "{}"
    assert len(Bag()) == 0
    assert list(Bag()) == []
    assert str(Bag(["a", "a"])) == "{a: 2}"
    assert repr(Bag(["a"])) == "Bag(['a'])"


def test_invalid():
    b = Bag()
    with pytest.raises(ValueError):
        b["a"] = -1
    with pytest.raises(ValueError):
        b["a"] = 1.5
    with pytest.raises(ValueError):
        Bag(5)


def test_not_implemented():
    b = Bag()
    assert b.__add__([1]) is NotImplemented
    assert b.__eq__([1]) is NotImplemented
    with pytest.raises(TypeError):
        b + [1]
