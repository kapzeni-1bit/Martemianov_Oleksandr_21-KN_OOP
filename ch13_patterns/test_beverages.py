import pytest

from ch13_patterns.beverages import (
    AddOn, Beverage, Caramel, Espresso, Milk, Sugar, Tea,
)


def test_base_beverages():
    assert Espresso().cost() == 2.0
    assert Tea().description() == "Tea"


def test_any_order_same_cost_different_description():
    a = Caramel(Milk(Tea()))
    b = Milk(Caramel(Tea()))
    assert a.cost() == b.cost() == pytest.approx(2.7)
    assert a.description() == "Tea, Milk, Caramel"
    assert b.description() == "Tea, Caramel, Milk"


def test_double_sugar():
    d = Sugar(Sugar(Espresso()))
    assert d.cost() == pytest.approx(2.4)
    assert d.description() == "Espresso, Sugar, Sugar"


def test_invalid_wrapped():
    with pytest.raises(TypeError):
        Milk("coffee")


def test_new_decorator_without_changing_existing():
    class Vanilla(AddOn):
        NAME, PRICE = "Vanilla", 0.9

    d = Vanilla(Milk(Espresso()))
    assert isinstance(d, Beverage)
    assert d.cost() == pytest.approx(3.4)
