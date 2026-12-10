import pytest

from ch09_exceptions.resources import Resource, opened


def test_resource_open_close():
    log = []
    r = Resource("A", log)
    assert r.closed
    with r as res:
        assert not res.closed
    assert r.closed
    assert log == ["open A", "close A"]


def test_nested_close_order():
    log = []
    with Resource("A", log), Resource("B", log):
        log.append("work")
    assert log == ["open A", "open B", "work", "close B", "close A"]


def test_nested_mixed_order():
    log = []
    with Resource("A", log):
        with opened("B", log):
            pass
    assert log == ["open A", "open B", "close B", "close A"]


def test_close_on_error_class():
    log = []
    with pytest.raises(ValueError):
        with Resource("A", log):
            raise ValueError("boom")
    assert log == ["open A", "close A"]


def test_close_on_error_generator():
    log = []
    with pytest.raises(ValueError):
        with opened("B", log) as name:
            assert name == "B"
            raise ValueError("boom")
    assert log == ["open B", "close B"]
