import pytest

from ch02_constructors.registry import Registry


@pytest.fixture(autouse=True)
def _clean():
    Registry.clear()
    yield
    Registry.clear()


def test_all_and_find():
    a, b = Registry("a"), Registry("b")
    assert Registry.all() == [a, b]
    assert Registry.find("b") is b


def test_find_missing_and_empty():
    assert Registry.all() == []
    assert Registry.find("x") is None


def test_clear():
    Registry("a")
    Registry.clear()
    assert Registry.all() == []


def test_all_returns_copy():
    Registry("a")
    Registry.all().clear()
    assert len(Registry.all()) == 1


def test_invalid_name():
    with pytest.raises(ValueError):
        Registry("")
    with pytest.raises(TypeError):
        Registry(1)
    assert Registry.all() == []
