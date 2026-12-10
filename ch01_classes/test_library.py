import pytest

from ch01_classes.book import Book
from ch01_classes.library import Library


def make_library():
    lib = Library()
    lib.add(Book("A", "X", 100))
    lib.add(Book("B", "X", 300))
    lib.add(Book("C", "Y", 50))
    return lib


def test_find_and_total():
    lib = make_library()
    assert [b.title for b in lib.find("X")] == ["A", "B"]
    assert lib.find("Z") == []
    assert lib.total_pages() == 450


def test_longest_and_empty():
    assert make_library().longest().title == "B"
    empty = Library()
    assert empty.longest() is None
    assert empty.total_pages() == 0


def test_independence_and_invalid():
    a, b = Library(), make_library()
    assert a.total_pages() == 0
    assert len(b.books) == 3
    with pytest.raises(TypeError):
        a.add("не книга")
