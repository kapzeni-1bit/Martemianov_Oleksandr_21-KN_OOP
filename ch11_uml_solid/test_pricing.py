"""Тести до задачі 11.5."""
import pytest

from ch11_uml_solid.employee_discount import EmployeeDiscount, registry_with_employee
from ch11_uml_solid.pricing import Discount, DiscountRegistry, price, price_legacy


@pytest.mark.parametrize("kind", ["regular", "vip", "student"])
@pytest.mark.parametrize("amount", [0, 1, 100, 99.5])
def test_behavior_preserved_vs_legacy(kind, amount):
    assert price(kind, amount) == pytest.approx(price_legacy(kind, amount))


def test_values():
    assert price("regular", 100) == 100
    assert price("vip", 100) == 80
    assert price("student", 100) == 90


def test_extension_without_modifying_existing_code():
    reg = registry_with_employee()
    assert price("employee", 200, reg) == 100
    assert price("vip", 100, reg) == 80  # старі стратегії працюють
    with pytest.raises(ValueError):  # глобальний реєстр не змінено
        price("employee", 200)


def test_unknown_kind():
    with pytest.raises(ValueError):
        price("alien", 10)


def test_negative_and_bad_amount():
    with pytest.raises(ValueError):
        price("vip", -1)
    with pytest.raises(TypeError):
        price("vip", "100")


def test_register_requires_discount():
    with pytest.raises(TypeError):
        DiscountRegistry().register("x", object())


def test_custom_strategy_in_test():
    class Half(Discount):
        def apply(self, amount):
            return amount / 2

    reg = DiscountRegistry()
    reg.register("half", Half())
    assert price("half", 10, reg) == 5
    assert isinstance(EmployeeDiscount(), Discount)
