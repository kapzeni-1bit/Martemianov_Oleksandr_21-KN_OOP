import pytest

from ch03_encapsulation.student import Student


def test_add_grade_and_tuple():
    s = Student(1, "Maria")
    s.add_grade(90)
    s.add_grade(75)
    assert s.grades == (90, 75)
    assert isinstance(s.grades, tuple)


def test_grade_boundaries_and_invalid():
    s = Student(1, "Maria")
    s.add_grade(0)
    s.add_grade(100)
    with pytest.raises(ValueError):
        s.add_grade(-1)
    with pytest.raises(ValueError):
        s.add_grade(101)
    with pytest.raises(ValueError):
        s.add_grade("A")


def test_id_is_read_only():
    s = Student(1, "Maria")
    with pytest.raises(AttributeError):
        s.id = 2
    assert s.id == 1


def test_grades_cannot_be_modified_externally():
    s = Student(1, "Maria")
    s.add_grade(80)
    with pytest.raises(AttributeError):
        s.grades = (100,)
    with pytest.raises(AttributeError):
        s.grades.append(100)
    assert s.grades == (80,)


def test_name_validation():
    s = Student(1, " Maria ")
    assert s.name == "Maria"
    with pytest.raises(ValueError):
        s.name = "  "
