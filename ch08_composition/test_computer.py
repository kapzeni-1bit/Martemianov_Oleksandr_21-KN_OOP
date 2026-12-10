import pytest
from ch08_composition.computer import Computer


def make():
    return Computer(("Ryzen", "6c", 200), ("Kingston", "16GB", 60), ("Samsung", "1TB", 90))


def test_total_price():
    assert make().total_price() == 350


def test_spec_contains_parts():
    s = make().spec()
    assert "Ryzen" in s and "16GB" in s and "Samsung" in s and "350" in s


def test_zero_price_allowed():
    assert Computer(("a", "x", 0), ("b", "y", 0), ("c", "z", 0)).total_price() == 0


def test_negative_price_raises():
    with pytest.raises(ValueError):
        Computer(("a", "x", -1), ("b", "y", 0), ("c", "z", 0))


def test_empty_name_raises():
    with pytest.raises(ValueError):
        Computer(("", "x", 1), ("b", "y", 0), ("c", "z", 0))


def test_parts_hidden():
    pc = make()
    assert not hasattr(pc, "parts") and not hasattr(pc, "cpu")
