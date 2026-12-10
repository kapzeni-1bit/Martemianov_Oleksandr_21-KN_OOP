import pytest

from ch01_classes.book import Book


def test_read_and_progress():
    b = Book("T", "A", 200)
    b.read(50)
    assert b.current_page == 50
    assert b.progress() == 25
    assert not b.is_finished()


def test_read_not_beyond_last_page():
    b = Book("T", "A", 100)
    b.read(150)
    assert b.current_page == 100
    assert b.is_finished()


def test_independence_and_invalid():
    a, b = Book("T1", "A", 10), Book("T2", "B", 10)
    a.read(5)
    assert b.current_page == 0
    with pytest.raises(ValueError):
        a.read(-1)
    with pytest.raises(ValueError):
        Book("T", "A", 0)
