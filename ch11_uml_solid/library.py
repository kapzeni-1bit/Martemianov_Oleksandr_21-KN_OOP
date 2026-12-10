"""Задача 11.1: Library за діаграмою класів.

Library o-- Book, Library o-- Member (агрегація),
Library *-- Loan (композиція: журнал позик належить бібліотеці).
"""
from ch11_uml_solid.library_errors import (
    BookNotAvailableError,
    BookNotFoundError,
    DuplicateError,
    LoanNotFoundError,
    MemberNotRegisteredError,
)
from ch11_uml_solid.library_models import Book, Loan, Member


class Library:
    def __init__(self):
        self._books: dict[str, Book] = {}
        self._members: dict[str, Member] = {}
        self._loans: list[Loan] = []  # журнал позик — належить бібліотеці

    def add_book(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("Очікується Book")
        if book.title in self._books:
            raise DuplicateError(f"Книга {book.title!r} уже є")
        self._books[book.title] = book

    def register(self, member: Member) -> None:
        if not isinstance(member, Member):
            raise TypeError("Очікується Member")
        if member.name in self._members:
            raise DuplicateError(f"Читач {member.name!r} уже зареєстрований")
        self._members[member.name] = member

    def lend(self, member: Member, title: str) -> Loan:
        if self._members.get(getattr(member, "name", None)) is not member:
            raise MemberNotRegisteredError(f"Читача {member!r} не зареєстровано")
        book = self._books.get(title)
        if book is None:
            raise BookNotFoundError(f"Книги {title!r} немає")
        if not book.is_available:
            raise BookNotAvailableError(f"Книга {title!r} уже видана")
        book._check_out()
        loan = Loan(member, book)
        self._loans.append(loan)
        return loan

    def return_book(self, loan: Loan) -> None:
        if not any(loan is item for item in self._loans):
            raise LoanNotFoundError("Такої позики немає в журналі")
        if loan.book.is_available:
            raise LoanNotFoundError("Книгу вже повернуто")
        loan.book._check_in()

    @property
    def loans(self) -> tuple[Loan, ...]:
        """Журнал усіх позик (копія — зовні змінити не можна)."""
        return tuple(self._loans)


if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("Кобзар", "Шевченко"))
    anna = Member("Анна")
    lib.register(anna)
    loan = lib.lend(anna, "Кобзар")
    print("Видано:", loan)
    try:
        lib.lend(anna, "Кобзар")
    except BookNotAvailableError as e:
        print("Помилка:", e)
    lib.return_book(loan)
    print("Журнал:", lib.loans)
