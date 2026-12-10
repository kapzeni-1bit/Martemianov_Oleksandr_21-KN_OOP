"""Тести до задачі 10.1."""
from ch10_collections.dataclasses_basics import (
    Point, Student, sort_points, student_to_dict, student_with,
)


def test_eq_and_repr():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_sorting_points():
    pts = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sort_points(pts) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert sort_points([]) == []


def test_student_defaults_not_shared():
    a, b = Student("A"), Student("B")
    a.grades.append(5)
    assert b.grades == [] and a.group == "КН-21"
    assert Student("A").average() == 0.0


def test_asdict_and_replace():
    s = Student("A", grades=[90, 80])
    assert student_to_dict(s) == {"name": "A", "group": "КН-21", "grades": [90, 80]}
    s2 = student_with(s, group="КН-22")
    assert s2.group == "КН-22" and s.group == "КН-21"
    assert s.average() == 85
