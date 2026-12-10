from ch01_classes.stack import Stack


def test_push_pop_lifo():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()


def test_empty_stack():
    s = Stack()
    assert s.pop() is None
    assert s.peek() is None
    assert s.size() == 0
    assert s.is_empty()


def test_independence():
    a, b = Stack(), Stack()
    a.push(5)
    assert a.size() == 1
    assert b.size() == 0
