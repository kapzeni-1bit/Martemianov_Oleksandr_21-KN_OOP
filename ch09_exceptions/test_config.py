import pytest

from ch09_exceptions.config import ConfigError, load_port


def test_valid_port():
    assert load_port({"port": "8080"}) == 8080
    assert load_port({"port": 1}) == 1
    assert load_port({"port": 65535}) == 65535


def test_missing_key_cause():
    with pytest.raises(ConfigError) as info:
        load_port({})
    assert isinstance(info.value.__cause__, KeyError)
    assert info.value.key == "port"


def test_not_a_number_cause():
    with pytest.raises(ConfigError) as info:
        load_port({"port": "abc"})
    assert isinstance(info.value.__cause__, ValueError)


@pytest.mark.parametrize("port", [0, 65536, -5])
def test_out_of_range(port):
    with pytest.raises(ConfigError) as info:
        load_port({"port": port})
    assert info.value.__cause__ is None


def test_none_value():
    with pytest.raises(ConfigError) as info:
        load_port({"port": None})
    assert isinstance(info.value.__cause__, TypeError)
