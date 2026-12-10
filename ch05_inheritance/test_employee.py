import pytest
from ch05_inheritance.employee import Developer, Employee, Manager, total_payroll


def test_pay():
    assert Employee("A", 1000).pay() == 1000
    assert Manager("B", 2000, 500).pay() == 2500
    assert Developer("C", 1500, 3).pay() == 1800


def test_total_payroll_and_empty():
    staff = [Employee("A", 1000), Manager("B", 2000, 500), Developer("C", 1500, 3)]
    assert total_payroll(staff) == 5300
    assert total_payroll([]) == 0


def test_isinstance():
    assert isinstance(Manager("B", 1, 1), Employee)
    assert not isinstance(Developer("C", 1, 1), Manager)


def test_invalid():
    with pytest.raises(ValueError):
        Employee("", 10)
    with pytest.raises(ValueError):
        Manager("B", 10, -1)
    with pytest.raises(ValueError):
        Developer("C", 10, -2)
    with pytest.raises(TypeError):
        total_payroll(["не працівник"])
