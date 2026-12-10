import pytest

from ch02_constructors.employee import Employee


def test_default_salary_and_count():
    before = Employee.count
    e = Employee("Іван")
    assert e.salary == 10000
    assert Employee.count == before + 1


def test_raise_salary():
    e = Employee("Марія", 20000)
    assert e.raise_salary(10) == pytest.approx(22000)
    assert e.raise_salary(0) == pytest.approx(22000)


def test_invalid_data():
    with pytest.raises(ValueError):
        Employee("")
    with pytest.raises(ValueError):
        Employee("A", -1)
    with pytest.raises(TypeError):
        Employee(5)
    with pytest.raises(TypeError):
        Employee("A", "много")
    with pytest.raises(ValueError):
        Employee("A").raise_salary(-5)
    with pytest.raises(TypeError):
        Employee("A").raise_salary("10")


def test_failed_creation_does_not_count():
    before = Employee.count
    with pytest.raises(ValueError):
        Employee("")
    assert Employee.count == before
