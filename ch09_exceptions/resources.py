"""Задача 9.6: менеджери ресурсів (клас і @contextmanager)."""

from contextlib import contextmanager


class Resource:
    """Ресурс із __enter__/__exit__; події пишуться у спільний log."""

    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.closed = True

    def __enter__(self):
        """Відкриває ресурс."""
        self.closed = False
        self.log.append(f"open {self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        """Закриває ресурс (також при помилці); виняток не гасить."""
        self.closed = True
        self.log.append(f"close {self.name}")
        return False


@contextmanager
def opened(name, log):
    """Генераторний менеджер: відкриває name, у finally закриває."""
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")


if __name__ == "__main__":
    log = []
    with Resource("A", log), opened("B", log):
        log.append("work")
    try:
        with opened("C", log):
            raise ValueError("помилка")
    except ValueError:
        pass
    print(log)
