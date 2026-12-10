"""Задача 11.1: моделі Book, Member, Loan за діаграмою класів."""


class Book:
    """Книга: публічні title/author, приватний прапорець available."""

    def __init__(self, title: str, author: str):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва книги не може бути порожньою")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Автор не може бути порожнім")
        self.title = title
        self.author = author
        self._available = True  # -available: bool

    @property
    def is_available(self) -> bool:
        return self._available

    def _check_out(self) -> None:
        """Службовий метод для Library."""
        self._available = False

    def _check_in(self) -> None:
        self._available = True

    def __repr__(self) -> str:
        return f"Book({self.title!r}, {self.author!r})"


class Member:
    """Читач."""

    def __init__(self, name: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я читача не може бути порожнім")
        self.name = name

    def __repr__(self) -> str:
        return f"Member({self.name!r})"


class Loan:
    """Позика: зв'язує читача та книгу. Порівнюється за ідентичністю."""

    def __init__(self, member: Member, book: Book):
        self.member = member
        self.book = book

    def __repr__(self) -> str:
        return f"Loan({self.member.name!r} -> {self.book.title!r})"
