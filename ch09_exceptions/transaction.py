"""Задача 9.5: менеджер контексту транзакції з відкатом."""

import copy


class Database:
    """Проста база даних на основі словника data."""

    def __init__(self, data=None):
        """Створює БД з початковими даними."""
        self.data = dict(data) if data else {}


class Transaction:
    """Менеджер контексту: при винятку відкочує зміни, виняток не гасить."""

    def __init__(self, db):
        self.db = db
        self._snapshot = None

    def __enter__(self):
        """Зберігає знімок даних і повертає БД."""
        self._snapshot = copy.deepcopy(self.db.data)
        return self.db

    def __exit__(self, exc_type, exc, tb):
        """Відкочує зміни при винятку; повертає False, щоб не гасити його."""
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self._snapshot)
        self._snapshot = None
        return False


if __name__ == "__main__":
    db = Database({"a": 1})
    with Transaction(db):
        db.data["b"] = 2
    print("після успіху:", db.data)
    try:
        with Transaction(db):
            db.data["c"] = 3
            del db.data["a"]
            raise RuntimeError("збій")
    except RuntimeError as e:
        print("виняток:", e, "| дані:", db.data)
