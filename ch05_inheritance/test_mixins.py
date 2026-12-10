from ch05_inheritance.mixins import Book, EqMixin, Point, ReprMixin


def test_repr():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Book("T", "A", 2000)) == "Book(title='T', author='A', year=2000)"


def test_eq():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)
    assert Book("T", "A", 1) == Book("T", "A", 1)
    assert Book("T", "A", 1) != Book("T", "A", 2)


def test_eq_different_types_and_hash():
    assert Point(1, 2) != "Point"
    assert Point(1, 2) != Book("T", "A", 1)
    assert len({Point(1, 2), Point(1, 2)}) == 1


def test_isinstance_mixins():
    p = Point(0, 0)
    assert isinstance(p, ReprMixin) and isinstance(p, EqMixin)
    assert repr(Point(0, 0)) == "Point(x=0, y=0)"
