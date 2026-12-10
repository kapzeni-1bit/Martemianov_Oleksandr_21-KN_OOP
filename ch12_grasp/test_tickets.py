"""Тести для tickets.py та group_ticket.py."""
import pytest

from ch12_grasp.group_ticket import Group
from ch12_grasp.tickets import Adult, Child, Senior, total


def test_total_by_type():
    assert total([Adult(), Child(), Senior()], 100) == pytest.approx(220)


def test_group_without_changing_total():
    assert total([Group(5), Adult()], 100) == pytest.approx(550)


def test_errors_and_empty():
    assert total([], 100) == 0
    with pytest.raises(ValueError):
        Adult().price(-1)
    with pytest.raises(ValueError):
        Group(0)
