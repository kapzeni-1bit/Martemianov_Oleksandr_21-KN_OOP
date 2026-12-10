"""Задача 5.8: міксини ReprMixin та EqMixin."""


class ReprMixin:
    """Автоматичний __repr__ за атрибутами екземпляра."""

    def __repr__(self):
        attrs = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({attrs})"


class EqMixin:
    """__eq__ (і узгоджений __hash__) за атрибутами екземпляра."""

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)

    def __hash__(self):
        return hash((type(self).__name__, tuple(sorted(vars(self).items()))))


class Point(ReprMixin, EqMixin):
    """Точка на площині."""

    def __init__(self, x, y):
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Книга."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


if __name__ == "__main__":
    print(Point(1, 2), Point(1, 2) == Point(1, 2), Point(1, 2) == Point(2, 1))
    b = Book("Кобзар", "Шевченко", 1840)
    print(b, b == Book("Кобзар", "Шевченко", 1840))
    print([c.__name__ for c in Point.__mro__])
