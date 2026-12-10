import pytest

from ch02_constructors.config import Config


def test_instance_overrides_default():
    c = Config(theme="dark")
    assert c.get("theme") == "dark"
    assert c.get("language") == Config.defaults["language"]


def test_objects_are_independent():
    a, b = Config(), Config()
    a.set("theme", "dark")
    assert a.get("theme") == "dark"
    assert b.get("theme") == "light"
    assert Config.defaults["theme"] == "light"


def test_missing_key():
    c = Config()
    assert c.get("nope") is None
    assert c.get("nope", 42) == 42


def test_invalid_key():
    with pytest.raises(ValueError):
        Config().set("", 1)
    with pytest.raises(ValueError):
        Config().set(5, 1)
