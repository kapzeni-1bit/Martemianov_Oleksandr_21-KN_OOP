from typing import Optional

from ch01_classes.book import Book


class Library:
    """Бібліотека, що містить список об'єктів Book."""

    def __init__(self) -> None:
        self.books: list[Book] = []

    def add(self, book: Book) -> None:
        """Додати книгу."""
        if not isinstance(book, Book):
            raise TypeError("Очікується об'єкт Book")
        self.books.append(book)

    def find(self, author: str) -> list[Book]:
        """Список книг заданого автора."""
        return [b for b in self.books if b.author == author]

    def total_pages(self) -> int:
        """Сумарна кількість сторінок."""
        return sum(b.pages for b in self.books)

    def longest(self) -> Optional[Book]:
        """Найдовша книга (None, якщо бібліотека порожня)."""
        return max(self.books, key=lambda b: b.pages) if self.books else None


if __name__ == "__main__":
    l1, l2 = Library(), Library()
    l1.add(Book("A", "X", 100))
    l1.add(Book("B", "X", 300))
    l2.add(Book("C", "Y", 50))
    print(l1.total_pages(), l2.total_pages(), l1.longest().title, len(l1.find("X")))
