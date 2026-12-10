import pytest
from ch04_magic_methods.money import Money


def test_add_sub_mul():
    a, b = Money(1050, "UAH"), Money(250, "UAH")
    assert a + b == Money(1300, "UAH")
    assert a - b == Money(800, "UAH")
    assert a * 2 == Money(2100, "UAH") == 2 * a
    assert a == Money(1050, "UAH")  # не змінено
    assert str(a) == "10.50 UAH"
    assert str(Money(-5, "usd")) == "-0.05 USD"
    assert repr(a) == "Money(1050, 'UAH')"


def test_compare_bool():
    assert Money(100) < Money(200)
    assert Money(200) >= Money(200)
    assert not Money(0)
    assert Money(1)
    assert Money(100, "USD") != Money(100, "UAH")


def test_sum():
    assert sum([Money(100), Money(250), Money(50)]) == Money(400)
    assert sum([], Money(0)) == Money(0)


def test_currency_mismatch():
    with pytest.raises(ValueError):
        Money(100, "UAH") + Money(100, "USD")
    with pytest.raises(ValueError):
        Money(100, "UAH") - Money(100, "USD")
    with pytest.raises(ValueError):
        Money(100, "UAH") < Money(100, "USD")


def test_invalid():
    with pytest.raises(ValueError):
        Money(1.5)
    with pytest.raises(ValueError):
        Money(100, "")
    with pytest.raises(ValueError):
        Money(True)


def test_not_implemented():
    m = Money(100)
    assert m.__add__("x") is NotImplemented
    assert m.__radd__(5) is NotImplemented
    assert m.__mul__("x") is NotImplemented
    assert m != 100
