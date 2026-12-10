import pytest
from ch04_magic_methods.version import Version


def test_numeric_compare():
    assert Version("1.2.10") > Version("1.2.9")
    assert Version("1.10") > Version("1.9.9")
    assert Version("2.0") >= Version("2.0")
    assert Version("1.0") <= Version("1.0.1")


def test_sorted_eq_hash_str():
    vs = [Version("1.2.10"), Version("1.2.9"), Version("1.2")]
    assert [str(v) for v in sorted(vs)] == ["1.2", "1.2.9", "1.2.10"]
    assert Version("1.2") == Version("1.2")
    assert hash(Version("1.2.3")) == hash(Version("1.2.3"))
    assert len({Version("1"), Version("1"), Version("2")}) == 2
    assert repr(Version("1.2")) == "Version('1.2')"


def test_single_component():
    assert Version("7") < Version("10")
    assert str(Version("7")) == "7"


def test_invalid():
    for bad in ["", "1..2", "a.b", "1.2.x", "-1.2", " "]:
        with pytest.raises(ValueError):
            Version(bad)
    with pytest.raises(ValueError):
        Version(12)


def test_not_implemented():
    v = Version("1.0")
    assert v.__eq__("1.0") is NotImplemented
    assert v.__lt__(1) is NotImplemented
    assert v != "1.0"
    with pytest.raises(TypeError):
        v < 1
