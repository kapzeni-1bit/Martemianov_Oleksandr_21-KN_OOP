import pytest
from ch05_inheritance.person import Person, Student, Teacher, students_only


def test_info_extends_base():
    assert Person("Іваненко", 30).info() == "Іваненко, 30 р."
    assert Student("Коваль", 19, "КН-11").info().endswith("студент групи КН-11")
    assert Student("Коваль", 19, "КН-11").info().startswith("Коваль, 19 р.")
    assert "кафедра Фізики" in Teacher("Мельник", 50, "Фізики").info()


def test_students_only():
    s = Student("A", 20, "G")
    people = [Person("B", 40), s, Teacher("C", 50, "K")]
    assert students_only(people) == [s]
    assert students_only([]) == []


def test_isinstance():
    t = Teacher("C", 50, "K")
    assert isinstance(t, Person) and not isinstance(t, Student)


def test_invalid():
    with pytest.raises(ValueError):
        Person("", 10)
    with pytest.raises(ValueError):
        Person("A", -1)
    with pytest.raises(ValueError):
        Student("A", 20, "")
    with pytest.raises(ValueError):
        Teacher("A", 20, " ")
