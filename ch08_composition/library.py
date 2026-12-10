"""Задача 8.3: агрегація Library і Book."""
import gc
import weakref


class Book:
    """Книга існує незалежно від бібліотеки."""

    def __init__(self, title, author="?"):
        if not isinstance(title, str) or not title:
            raise ValueError("title must be a non-empty string")
        self.title = title
        self.author = author

    def __repr__(self):
        return f"Book({self.title!r})"


class Library:
    """Бібліотека. Зв'язок: АГРЕГАЦІЯ — книги створюються ззовні й
    передаються бібліотеці; знищення бібліотеки не знищує книги."""

    def __init__(self):
        self._books = []

    def add(self, book):
        if not isinstance(book, Book):
            raise TypeError("book must be a Book")
        self._books.append(book)

    def titles(self):
        return tuple(b.title for b in self._books)

    def __len__(self):
        return len(self._books)

    def take(self, title):
        for i, b in enumerate(self._books):
            if b.title == title:
                return self._books.pop(i)
        raise LookupError(f"no book {title!r}")


class Reader:
    """Читач, що тимчасово тримає книги."""

    def __init__(self, name):
        self.name = name
        self._books = []

    @property
    def books(self):
        return tuple(self._books)

    def borrow(self, library, title):
        self._books.append(library.take(title))

    def give_back(self, library, title):
        for i, b in enumerate(self._books):
            if b.title == title:
                library.add(self._books.pop(i))
                return
        raise LookupError(f"reader has no book {title!r}")


if __name__ == "__main__":
    book = Book("Kobzar", "Shevchenko")
    lib = Library()
    lib.add(book)
    ref = weakref.ref(book)
    del lib
    gc.collect()
    print("Книга жива після знищення бібліотеки:", ref() is book)
