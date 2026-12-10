"""Задача 11.1: винятки бібліотеки."""


class LibraryError(Exception):
    """Базова помилка бібліотеки."""


class BookNotFoundError(LibraryError):
    """Книги з такою назвою немає в каталозі."""


class BookNotAvailableError(LibraryError):
    """Книга вже видана."""


class MemberNotRegisteredError(LibraryError):
    """Читача не зареєстровано."""


class DuplicateError(LibraryError):
    """Книга або читач уже існує."""


class LoanNotFoundError(LibraryError):
    """Позики немає в журналі або її вже закрито."""
