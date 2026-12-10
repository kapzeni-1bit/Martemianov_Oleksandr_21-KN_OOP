"""Тести для todo.py."""
from ch12_grasp.todo import TodoController, TodoList, run_ui


def make():
    return TodoController(TodoList())


def test_add_done_list():
    c = make()
    assert c.handle("add молоко") == "added"
    assert c.handle("done 1") == "done"
    assert c.handle("list") == "1. [x] молоко"


def test_errors():
    c = make()
    assert c.handle("done 5").startswith("error")
    assert c.handle("done abc").startswith("error")
    assert c.handle("add ").startswith("error")
    assert c.handle("fly").startswith("error")
    assert c.handle("") .startswith("error")
    assert c.handle("list") == "empty"


def test_run_ui():
    out = run_ui(make(), ["add a", "list"])
    assert out == ["added", "1. [ ] a"]
