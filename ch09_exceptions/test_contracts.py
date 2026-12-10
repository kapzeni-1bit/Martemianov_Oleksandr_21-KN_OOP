import math

import pytest

from ch09_exceptions.contracts import ContractError, Stack, ensures, isqrt, requires


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 15, 16, 17, 10**12])
def test_isqrt_values(n):
    assert isqrt(n) == math.isqrt(n)


def test_isqrt_negative_violates_requires():
    with pytest.raises(ContractError) as info:
        isqrt(-1)
    assert info.value.kind == "requires"
    assert info.value.func == "isqrt"


def test_stack_pop():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2
    assert s.pop() == 1


def test_stack_pop_empty():
    with pytest.raises(ContractError) as info:
        Stack().pop()
    assert info.value.kind == "requires"
    assert "порожнім" in info.value.message


def test_ensures_violation():
    @ensures(lambda r, x: r > x, "результат має бути більшим")
    def bad(x):
        return x

    with pytest.raises(ContractError) as info:
        bad(1)
    assert info.value.kind == "ensures"


def test_requires_keeps_metadata():
    @requires(lambda x: x > 0, "x>0")
    def f(x):
        """doc"""
        return x

    assert f.__name__ == "f"
    assert f.__doc__ == "doc"
    assert f(1) == 1
