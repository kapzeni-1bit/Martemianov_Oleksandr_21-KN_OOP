import pytest

from ch13_patterns.editor import Command, DeleteCommand, InsertCommand, TextEditor
from ch13_patterns.editor_history import History


def test_execute_undo_redo():
    ed, h = TextEditor("Hello"), History()
    h.execute(InsertCommand(ed, 5, " world"))
    h.execute(DeleteCommand(ed, 0, 1))
    assert ed.text == "ello world"
    h.undo()
    assert ed.text == "Hello world"
    h.undo()
    assert ed.text == "Hello"
    h.redo()
    assert ed.text == "Hello world"


def test_new_command_clears_redo():
    ed, h = TextEditor(), History()
    h.execute(InsertCommand(ed, 0, "a"))
    h.undo()
    assert h.can_redo()
    h.execute(InsertCommand(ed, 0, "b"))
    assert not h.can_redo()
    assert ed.text == "b"


def test_empty_history_errors():
    h = History()
    with pytest.raises(IndexError):
        h.undo()
    with pytest.raises(IndexError):
        h.redo()


def test_invalid_positions():
    ed, h = TextEditor("abc"), History()
    with pytest.raises(ValueError):
        h.execute(InsertCommand(ed, 10, "x"))
    with pytest.raises(ValueError):
        h.execute(DeleteCommand(ed, 0, -1))
    assert ed.text == "abc"
    assert not h.can_undo()


def test_delete_beyond_end_and_undo():
    ed, h = TextEditor("abc"), History()
    h.execute(DeleteCommand(ed, 1, 100))
    assert ed.text == "a"
    h.undo()
    assert ed.text == "abc"


def test_custom_command_extension():
    class Upper(Command):
        def __init__(self, ed):
            self.ed, self.old = ed, ""

        def execute(self):
            self.old, self.ed.text = self.ed.text, self.ed.text.upper()

        def undo(self):
            self.ed.text = self.old

    ed, h = TextEditor("abc"), History()
    h.execute(Upper(ed))
    assert ed.text == "ABC"
    h.undo()
    assert ed.text == "abc"
