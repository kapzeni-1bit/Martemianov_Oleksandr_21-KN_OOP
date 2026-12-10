import pytest
from ch08_composition.team import Employee, Team


def test_add_updates_both_sides():
    e, t = Employee("A", 100), Team("t")
    t.add_member(e)
    assert t.members == (e,) and e.teams == (t,)


def test_many_to_many_and_salary():
    a, b = Employee("A", 100), Employee("B", 200)
    t1, t2 = Team("1"), Team("2")
    t1.add_member(a)
    t1.add_member(b)
    t2.add_member(a)
    assert t1.total_salary() == 300 and t2.total_salary() == 100
    assert len(a.teams) == 2


def test_remove_both_sides():
    e, t = Employee("A", 100), Team("t")
    t.add_member(e)
    t.remove_member(e)
    assert t.members == () and e.teams == () and t.total_salary() == 0


def test_add_twice_no_duplicate():
    e, t = Employee("A", 1), Team("t")
    t.add_member(e)
    t.add_member(e)
    assert len(t.members) == 1 and len(e.teams) == 1


def test_remove_non_member():
    with pytest.raises(LookupError):
        Team("t").remove_member(Employee("A", 1))


def test_invalid_data():
    with pytest.raises(ValueError):
        Employee("A", -5)
    with pytest.raises(TypeError):
        Team("t").add_member("x")
