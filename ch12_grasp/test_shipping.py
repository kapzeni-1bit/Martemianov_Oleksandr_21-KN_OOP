"""Тести для shipping.py."""
from ch12_grasp.shipping import Address, City, Customer, Shipping


def test_cost_known_city():
    c = Customer("a", Address("s", City("Київ")))
    assert Shipping({"Київ": 50}).cost(c) == 50


def test_default_cost():
    c = Customer("a", Address("s", City("Львів")))
    assert Shipping({"Київ": 50}, default=120).cost(c) == 120


def test_any_object_with_city_name():
    class Fake:
        def city_name(self):
            return "Одеса"

    assert Shipping({"Одеса": 70}).cost(Fake()) == 70
