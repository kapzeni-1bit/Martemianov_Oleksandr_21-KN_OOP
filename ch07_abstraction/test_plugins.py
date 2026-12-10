import pytest
from ch07_abstraction.plugins import Plugin, PluginManager, Upper, Exclaim


def test_plugin_abstract():
    with pytest.raises(TypeError):
        Plugin()


def test_run_all_in_order():
    m = PluginManager()
    m.register(Upper)
    m.register(Exclaim)
    assert m.names == ["upper", "exclaim"]
    assert m.run_all("hi") == "HI!"


def test_empty_manager():
    assert PluginManager().run_all("x") == "x"


@pytest.mark.parametrize("bad", [int, "Upper", Upper(), None])
def test_register_rejects(bad):
    with pytest.raises(TypeError):
        PluginManager().register(bad)
