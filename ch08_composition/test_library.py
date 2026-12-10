import gc
import weakref

import pytest
from ch08_composition.library import Book, Library, Reader


def setup():
    lib = Library()
    lib.add(Book("A"))
    lib.add(Book("B"))
    return lib, Reader("r")


def test_borrow_moves_book():
    lib, r = setup()
    r.borrow(lib, "A")
    assert lib.titles() == ("B",)
    assert [b.title for b in r.books] == ["A"]


def test_give_back():
    lib, r = setup()
    r.borrow(lib, "A")
    r.give_back(lib, "A")
    assert len(lib) == 2 and r.books == ()


def test_missing_book_raises():
    lib, r = setup()
    with pytest.raises(LookupError):
        r.borrow(lib, "Z")
    with pytest.raises(LookupError):
        r.give_back(lib, "A")


def test_add_wrong_type():
    with pytest.raises(TypeError):
        Library().add("book")


def test_empty_title():
    with pytest.raises(ValueError):
        Book("")


def test_books_survive_library():
    book = Book("Kobzar")
    lib = Library()
    lib.add(book)
    ref = weakref.ref(book)
    del lib
    gc.collect()
    assert ref() is book
