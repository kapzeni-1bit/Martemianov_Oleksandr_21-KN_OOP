"""Тести до задачі 11.1."""
import pytest

from ch11_uml_solid.library import Library
from ch11_uml_solid.library_errors import (
    BookNotAvailableError,
    BookNotFoundError,
    DuplicateError,
    LibraryError,
    LoanNotFoundError,
    MemberNotRegisteredError,
)
from ch11_uml_solid.library_models import Book, Member


@pytest.fixture
def lib():
    library = Library()
    library.add_book(Book("Кобзар", "Шевченко"))
    library.register(Member("Анна"))
    return library


def member(lib_, name="Анна"):
    return lib_._members[name]


def test_lend_creates_loan_and_marks_unavailable(lib):
    anna = member(lib)
    loan = lib.lend(anna, "Кобзар")
    assert loan.member is anna
    assert loan.book.title == "Кобзар"
    assert not loan.book.is_available
    assert lib.loans == (loan,)


def test_lend_unknown_book(lib):
    with pytest.raises(BookNotFoundError):
        lib.lend(member(lib), "Немає такої")


def test_lend_already_lent(lib):
    lib.lend(member(lib), "Кобзар")
    with pytest.raises(BookNotAvailableError):
        lib.lend(member(lib), "Кобзар")


def test_lend_unregistered_member(lib):
    with pytest.raises(MemberNotRegisteredError):
        lib.lend(Member("Чужий"), "Кобзар")


def test_return_book_makes_available_again(lib):
    loan = lib.lend(member(lib), "Кобзар")
    lib.return_book(loan)
    assert loan.book.is_available
    lib.lend(member(lib), "Кобзар")  # можна позичити знову
    assert len(lib.loans) == 2


def test_return_twice_or_foreign_loan(lib):
    loan = lib.lend(member(lib), "Кобзар")
    lib.return_book(loan)
    with pytest.raises(LoanNotFoundError):
        lib.return_book(loan)
    other = Library()
    other.add_book(Book("X", "Y"))
    other.register(Member("Анна"))
    foreign = other.lend(other._members["Анна"], "X")
    with pytest.raises(LoanNotFoundError):
        lib.return_book(foreign)


def test_duplicates_and_bad_input(lib):
    with pytest.raises(DuplicateError):
        lib.add_book(Book("Кобзар", "Інший"))
    with pytest.raises(DuplicateError):
        lib.register(Member("Анна"))
    with pytest.raises(TypeError):
        lib.add_book("not a book")
    with pytest.raises(ValueError):
        Book("", "Автор")
    with pytest.raises(ValueError):
        Member("  ")


def test_all_errors_share_base(lib):
    with pytest.raises(LibraryError):
        lib.lend(member(lib), "?")


def test_loans_journal_is_a_copy(lib):
    lib.lend(member(lib), "Кобзар")
    journal = lib.loans
    assert isinstance(journal, tuple)
