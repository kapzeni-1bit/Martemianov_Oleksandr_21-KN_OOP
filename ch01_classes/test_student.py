import pytest

from ch01_classes.student import Student


def test_average_and_best():
    s = Student("A")
    s.add_grade(80)
    s.add_grade(100)
    assert s.average() == 90
    assert s.best() == 100


def test_empty():
    s = Student("A")
    assert s.average() == 0.0
    assert s.best() is None
    assert not s.has_debt()


def test_debt_independence_invalid():
    a, b = Student("A"), Student("B")
    a.add_grade(59)
    b.add_grade(60)
    assert a.has_debt()
    assert not b.has_debt()
    with pytest.raises(ValueError):
        a.add_grade(101)
    with pytest.raises(ValueError):
        a.add_grade(-1)
