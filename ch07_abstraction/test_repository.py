import pytest
from ch07_abstraction.repository import Repository, InMemoryRepository, Student


def test_repository_abstract():
    with pytest.raises(TypeError):
        Repository()


def test_add_get_all():
    r = InMemoryRepository()
    assert r.all() == []
    r.add(Student(1, "A"))
    r.add(Student(2, "B"))
    assert r.get(1).name == "A"
    assert len(r.all()) == 2


def test_duplicate():
    r = InMemoryRepository()
    r.add(Student(1, "A"))
    with pytest.raises(ValueError):
        r.add(Student(1, "B"))


def test_remove_and_missing():
    r = InMemoryRepository()
    r.add(Student(1, "A"))
    r.remove(1)
    assert r.all() == []
    with pytest.raises(KeyError):
        r.get(1)
    with pytest.raises(KeyError):
        r.remove(1)
