"""Тести до задачі 10.8."""
import pytest

from ch10_collections.tasks import Status, Priority, Task, by_status, next_task


def test_advance():
    t = Task("a")
    t.advance()
    assert t.status is Status.DOING
    t.advance()
    assert t.status is Status.DONE
    with pytest.raises(ValueError):
        t.advance()


def test_priority_intenum():
    assert Priority.HIGH > Priority.LOW
    assert Priority.MEDIUM == 2


def test_by_status():
    tasks = [Task("a"), Task("b", status=Status.DONE)]
    assert [t.title for t in by_status(tasks, Status.DONE)] == ["b"]
    assert by_status([], Status.TODO) == []


def test_next_task():
    tasks = [
        Task("low", Priority.LOW),
        Task("high-done", Priority.HIGH, Status.DONE),
        Task("mid", Priority.MEDIUM),
    ]
    assert next_task(tasks).title == "mid"
    assert next_task([]) is None
    assert next_task([Task("x", status=Status.DONE)]) is None
