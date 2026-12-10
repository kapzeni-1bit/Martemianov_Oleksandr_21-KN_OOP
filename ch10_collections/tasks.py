"""Задача 10.8: Enum, IntEnum та dataclass Task."""
from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Стан завдання."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Пріоритет (можна порівнювати як числа)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


_NEXT = {Status.TODO: Status.DOING, Status.DOING: Status.DONE}


@dataclass
class Task:
    """Завдання."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self) -> None:
        """Переводить на наступний статус; для done — ValueError."""
        if self.status not in _NEXT:
            raise ValueError("завдання вже виконано")
        self.status = _NEXT[self.status]


def by_status(tasks, status):
    """Завдання із заданим статусом."""
    return [t for t in tasks if t.status == status]


def next_task(tasks):
    """Незавершене завдання з найвищим пріоритетом (або None)."""
    open_tasks = [t for t in tasks if t.status != Status.DONE]
    return max(open_tasks, key=lambda t: t.priority, default=None)


if __name__ == "__main__":
    ts = [Task("a", Priority.LOW), Task("b", Priority.HIGH)]
    print(next_task(ts))
    ts[1].advance()
    print(by_status(ts, Status.DOING))
