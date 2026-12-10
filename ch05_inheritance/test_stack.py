import pytest
from ch05_inheritance.stack import (CountingStack, EmptyStackError,
                                    LimitedStack, Stack, StackOverflowError)


def test_stack_basic_and_empty():
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.pop() == 2 and len(s) == 1
    s.pop()
    with pytest.raises(EmptyStackError):
        s.pop()


def test_limited_overflow():
    s = LimitedStack(2)
    s.push(1)
    s.push(2)
    with pytest.raises(StackOverflowError):
        s.push(3)
    assert len(s) == 2


def test_limited_invalid_size():
    with pytest.raises(ValueError):
        LimitedStack(0)
    with pytest.raises(ValueError):
        LimitedStack("5")


def test_counting():
    s = CountingStack()
    assert s.push_count == 0
    for i in range(3):
        s.push(i)
    s.pop()
    assert s.push_count == 3 and len(s) == 2


def test_isinstance():
    assert isinstance(LimitedStack(1), Stack)
    assert isinstance(CountingStack(), Stack)
    assert not isinstance(CountingStack(), LimitedStack)
