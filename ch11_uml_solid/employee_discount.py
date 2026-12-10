"""Задача 11.5: EmployeeDiscount — розширення БЕЗ змін pricing.py."""
from ch11_uml_solid.pricing import Discount, DiscountRegistry, default_registry, price


class EmployeeDiscount(Discount):
    def apply(self, amount: float) -> float:
        return amount * 0.5


def registry_with_employee() -> DiscountRegistry:
    reg = default_registry()
    reg.register("employee", EmployeeDiscount())
    return reg


if __name__ == "__main__":
    print(price("employee", 200, registry_with_employee()))
