"""Тести для course.py."""
import pytest

from ch12_grasp.course import Course


def test_enroll_and_students_tuple():
    c = Course("OOP", 2)
    c.enroll("a")
    c.enroll("b")
    assert c.students() == ("a", "b")
    assert isinstance(c.students(), tuple)


def test_duplicate_and_overflow():
    c = Course("OOP", 1)
    c.enroll("a")
    with pytest.raises(ValueError):
        c.enroll("a")
    with pytest.raises(ValueError):
        c.enroll("b")


def test_bad_capacity():
    with pytest.raises(ValueError):
        Course("x", 0)
