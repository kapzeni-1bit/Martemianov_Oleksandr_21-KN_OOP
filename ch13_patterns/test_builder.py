import dataclasses

import pytest

from ch13_patterns.builder import Pizza, PizzaBuilder, PizzaDirector


def test_build_valid():
    p = PizzaBuilder().size("large").sauce("tomato").topping("ham").build()
    assert p == Pizza("large", "tomato", ("ham",))


def test_minimal_pizza_has_no_toppings():
    assert PizzaBuilder().size("small").sauce("pesto").build().toppings == ()


def test_missing_required():
    with pytest.raises(ValueError):
        PizzaBuilder().sauce("tomato").build()
    with pytest.raises(ValueError):
        PizzaBuilder().size("small").build()


def test_invalid_values():
    with pytest.raises(ValueError):
        PizzaBuilder().size("huge")
    with pytest.raises(ValueError):
        PizzaBuilder().topping("")


def test_pizza_immutable():
    p = PizzaDirector().margherita()
    with pytest.raises(dataclasses.FrozenInstanceError):
        p.size = "small"


def test_director_recipes_and_extension():
    assert "pepperoni" in PizzaDirector().pepperoni().toppings

    class VeganDirector(PizzaDirector):
        def vegan(self):
            return (self._factory().size("small").sauce("pesto")
                    .topping("tofu").build())

    assert VeganDirector().vegan().toppings == ("tofu",)
