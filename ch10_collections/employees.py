"""Задача 10.9: робота зі списком працівників."""
from dataclasses import dataclass
from collections import defaultdict


@dataclass
class Employee:
    """Працівник."""

    name: str
    dept: str
    salary: float


def sort_employees(items):
    """Сортування за відділом, далі за зарплатою за спаданням."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items, key):
    """Групує елементи у словник {key(item): [items]}."""
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def top_n(items, n):
    """n працівників з найбільшою зарплатою."""
    if n < 0:
        raise ValueError("n має бути невід'ємним")
    return sorted(items, key=lambda e: e.salary, reverse=True)[:n]


def dept_totals(items):
    """Сумарна зарплата по відділах."""
    totals = defaultdict(float)
    for e in items:
        totals[e.dept] += e.salary
    return dict(totals)


if __name__ == "__main__":
    staff = [Employee("A", "IT", 100), Employee("B", "HR", 80), Employee("C", "IT", 120)]
    print(sort_employees(staff))
    print(top_n(staff, 2), dept_totals(staff))
    print(group_by(staff, lambda e: e.dept))
