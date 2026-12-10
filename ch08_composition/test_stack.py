import pytest
from ch08_composition.stack import Stack


def test_lifo():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.pop() == 2 and s.pop() == 1
    assert s.size() == 0


def test_empty_errors():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_peek_does_not_remove():
    s = Stack()
    s.push("x")
    s.peek()
    assert s.size() == 1


@pytest.mark.parametrize("name", ["append", "insert", "sort"])
def test_no_list_methods(name):
    assert not hasattr(Stack(), name)


def test_not_a_list():
    assert not isinstance(Stack(), list)
