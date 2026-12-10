"""Тести до задачі 11.9."""
import pytest

from ch11_uml_solid.payroll import (
    Employee,
    GodEmployee,
    Payroll,
    SalaryStrategy,
    default_strategies,
)
from ch11_uml_solid.payroll_io import InMemoryEmployeeRepository, TextPayslipFormatter


def make_payroll(strategies=None):
    repo = InMemoryEmployeeRepository()
    return Payroll(strategies or default_strategies(), repo, TextPayslipFormatter()), repo


@pytest.mark.parametrize("position", ["developer", "manager", "intern"])
def test_behavior_preserved_vs_god_class(position):
    payroll, repo = make_payroll()
    god = GodEmployee("Анна", position, 1000)
    assert payroll.run(Employee("Анна", position, 1000)) == god.payslip()
    god.save()
    assert repo.rows == god.saved


def test_salaries():
    payroll, _ = make_payroll()
    assert payroll.salary_of(Employee("a", "developer", 1000)) == pytest.approx(1200)
    assert payroll.salary_of(Employee("a", "manager", 1000)) == pytest.approx(1500)
    assert payroll.salary_of(Employee("a", "intern", 1000)) == pytest.approx(500)


def test_extension_new_position_without_changes():
    class DirectorSalary(SalaryStrategy):
        def calculate(self, base):
            return base * 3

    strategies = default_strategies()
    strategies["director"] = DirectorSalary()
    payroll, repo = make_payroll(strategies)
    text = payroll.run(Employee("Іван", "director", 100))
    assert "300.00" in text
    assert repo.rows == [("Іван", "director", 300)]


def test_unknown_position():
    payroll, repo = make_payroll()
    with pytest.raises(ValueError):
        payroll.run(Employee("a", "wizard", 1))
    assert repo.rows == []  # нічого не збережено


def test_invalid_employee_and_input():
    with pytest.raises(ValueError):
        Employee("", "intern", 1)
    with pytest.raises(ValueError):
        Employee("a", "intern", -1)
    payroll, _ = make_payroll()
    with pytest.raises(TypeError):
        payroll.run("not employee")


def test_zero_base():
    payroll, repo = make_payroll()
    payroll.run(Employee("a", "manager", 0))
    assert repo.rows == [("a", "manager", 0)]
