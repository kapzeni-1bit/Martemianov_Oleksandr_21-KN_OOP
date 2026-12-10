import pytest
from ch06_polymorphism.generics import largest, TypedList, Version


def test_largest_numbers_strings_custom():
    assert largest([3, 9, 2]) == 9
    assert largest(["a", "zz", "b"]) == "zz"
    assert largest([Version(1, 2), Version(2), Version(1, 9)]).major == 2


def test_largest_key():
    assert largest(["aaa", "b", "cc"], key=len) == "aaa"


def test_largest_empty():
    with pytest.raises(ValueError):
        largest([])


def test_typed_list_accepts():
    tl = TypedList(int)
    tl.append(1)
    tl.extend([2, 3])
    assert list(tl) == [1, 2, 3] and len(tl) == 3 and tl[0] == 1


def test_typed_list_rejects():
    tl = TypedList(str)
    with pytest.raises(TypeError):
        tl.append(1)
    with pytest.raises(TypeError):
        tl.extend(["a", 2])
    assert len(tl) == 0
