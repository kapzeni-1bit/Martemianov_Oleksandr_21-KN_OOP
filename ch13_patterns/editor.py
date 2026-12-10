"""Задача 13.8 — патерн Command (редактор і команди)."""

from abc import ABC, abstractmethod


class TextEditor:
    """Receiver: зберігає текст."""

    def __init__(self, text=""):
        self.text = text

    def insert(self, pos, text):
        if not 0 <= pos <= len(self.text):
            raise ValueError("position out of range")
        self.text = self.text[:pos] + text + self.text[pos:]

    def delete(self, pos, length):
        if length < 0 or not 0 <= pos <= len(self.text):
            raise ValueError("invalid position or length")
        removed = self.text[pos:pos + length]
        self.text = self.text[:pos] + self.text[pos + length:]
        return removed


class Command(ABC):
    """Command: виконання та скасування дії."""

    @abstractmethod
    def execute(self): ...

    @abstractmethod
    def undo(self): ...


class InsertCommand(Command):
    def __init__(self, editor, pos, text):
        self.editor, self.pos, self.text = editor, pos, text

    def execute(self):
        self.editor.insert(self.pos, self.text)

    def undo(self):
        self.editor.delete(self.pos, len(self.text))


class DeleteCommand(Command):
    def __init__(self, editor, pos, length):
        self.editor, self.pos, self.length = editor, pos, length
        self._removed = ""

    def execute(self):
        self._removed = self.editor.delete(self.pos, self.length)

    def undo(self):
        self.editor.insert(self.pos, self._removed)


if __name__ == "__main__":
    from .editor_history import History

    ed, h = TextEditor("Hello"), History()
    h.execute(InsertCommand(ed, 5, " world"))
    h.execute(DeleteCommand(ed, 0, 1))
    print(ed.text)
    h.undo()
    h.undo()
    h.redo()
    print(ed.text)
