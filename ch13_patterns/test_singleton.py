import pytest

from ch13_patterns.singleton import AppConfig


@pytest.fixture(autouse=True)
def _clean():
    AppConfig().reset()
    yield
    AppConfig().reset()


def test_same_instance():
    assert AppConfig() is AppConfig()


def test_set_get_and_default():
    AppConfig().set("a", 1)
    assert AppConfig().get("a") == 1
    assert AppConfig().get("missing") is None
    assert AppConfig().get("missing", 5) == 5


def test_reset_keeps_instance_clears_data():
    cfg = AppConfig()
    cfg.set("a", 1)
    cfg.reset()
    assert AppConfig() is cfg
    assert cfg.get("a") is None


def test_invalid_key():
    with pytest.raises(ValueError):
        AppConfig().set("", 1)
    with pytest.raises(ValueError):
        AppConfig().set(5, 1)


def test_extension_subclass_without_changing_base():
    class Cfg2(AppConfig):
        _instance = None

    assert Cfg2() is Cfg2()
    assert Cfg2() is not AppConfig()
