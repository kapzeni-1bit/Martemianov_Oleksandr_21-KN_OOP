import pytest
from ch04_magic_methods.playlist import Playlist


def test_container_protocol():
    p = Playlist(["a", "b", "c"])
    assert len(p) == 3
    assert p[0] == "a" and p[-1] == "c"
    assert "b" in p and "z" not in p
    assert list(p) == ["a", "b", "c"]
    assert isinstance(p[1:], Playlist)
    assert list(p[1:]) == ["b", "c"]


def test_bool_empty():
    assert not Playlist()
    assert len(Playlist()) == 0
    assert Playlist(["x"])


def test_add_and_iadd():
    a, b = Playlist(["a"]), Playlist(["b"])
    c = a + b
    assert list(c) == ["a", "b"]
    assert list(a) == ["a"] and list(b) == ["b"]
    a += "z"
    assert list(a) == ["a", "z"]


def test_str_repr():
    p = Playlist(["a", "b"], name="Mix")
    assert str(p) == "Mix: a, b"
    assert repr(p) == "Playlist(['a', 'b'], name='Mix')"


def test_invalid():
    with pytest.raises(ValueError):
        Playlist([1])
    with pytest.raises(ValueError):
        Playlist(["a"], name="")
    with pytest.raises(ValueError):
        Playlist("abc")
    p = Playlist()
    with pytest.raises(ValueError):
        p += " "
    with pytest.raises(IndexError):
        Playlist()[0]


def test_not_implemented():
    p = Playlist(["a"])
    assert p.__add__(["b"]) is NotImplemented
    assert p.__iadd__(5) is NotImplemented
    with pytest.raises(TypeError):
        p += 5
