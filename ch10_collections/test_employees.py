"""Тести до задачі 10.9."""
import pytest

from ch10_collections.employees import (
    Employee, sort_employees, group_by, top_n, dept_totals,
)

STAFF = [
    Employee("A", "IT", 100),
    Employee("B", "HR", 80),
    Employee("C", "IT", 120),
]


def test_sort():
    assert [e.name for e in sort_employees(STAFF)] == ["B", "C", "A"]
    assert sort_employees([]) == []


def test_group_by():
    g = group_by(STAFF, lambda e: e.dept)
    assert set(g) == {"IT", "HR"} and len(g["IT"]) == 2
    assert group_by([], lambda e: e) == {}


def test_top_n():
    assert [e.name for e in top_n(STAFF, 2)] == ["C", "A"]
    assert top_n(STAFF, 0) == []
    assert len(top_n(STAFF, 10)) == 3
    with pytest.raises(ValueError):
        top_n(STAFF, -1)


def test_dept_totals():
    assert dept_totals(STAFF) == {"IT": 220, "HR": 80}
    assert dept_totals([]) == {}
