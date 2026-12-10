"""Задача 13.8 — Invoker історії команд (undo/redo)."""


class History:
    """Invoker: виконує команди та веде стеки undo/redo."""

    def __init__(self):
        self._done = []
        self._undone = []

    def execute(self, command):
        command.execute()
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        if not self._done:
            raise IndexError("nothing to undo")
        cmd = self._done.pop()
        cmd.undo()
        self._undone.append(cmd)

    def redo(self):
        if not self._undone:
            raise IndexError("nothing to redo")
        cmd = self._undone.pop()
        cmd.execute()
        self._done.append(cmd)

    def can_undo(self):
        return bool(self._done)

    def can_redo(self):
        return bool(self._undone)


if __name__ == "__main__":
    print("see editor.py demo")
