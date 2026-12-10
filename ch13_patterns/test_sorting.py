import pytest

from ch13_patterns.sorting import (
    BubbleSort, InsertionSort, MergeSort, Sorter, SortStrategy,
)
from ch13_patterns.sorting_counting import CountingStrategy

DATA = [5, 2, 9, 1, 5, 6, -3]


@pytest.mark.parametrize("cls", [BubbleSort, InsertionSort, MergeSort])
def test_strategies_sort(cls):
    assert Sorter(cls()).sort(DATA) == sorted(DATA)


@pytest.mark.parametrize("cls", [BubbleSort, InsertionSort, MergeSort])
def test_edge_cases_and_no_mutation(cls):
    assert cls().sort([]) == []
    assert cls().sort([1]) == [1]
    src = [3, 1, 2]
    cls().sort(src)
    assert src == [3, 1, 2]


def test_swap_strategy_at_runtime():
    s = Sorter(BubbleSort())
    s.strategy = MergeSort()
    assert isinstance(s.strategy, MergeSort)
    assert s.sort(DATA) == sorted(DATA)


def test_invalid_strategy():
    with pytest.raises(TypeError):
        Sorter("bubble")
    with pytest.raises(TypeError):
        CountingStrategy(object())


def test_counting_strategy():
    c = CountingStrategy(BubbleSort())
    assert c.sort([3, 2, 1]) == [1, 2, 3]
    assert c.comparisons == 3
    c.sort([])
    assert c.comparisons == 0
    s = Sorter(CountingStrategy(MergeSort()))
    assert s.sort(DATA) == sorted(DATA)
    assert s.strategy.comparisons > 0


def test_custom_strategy_extension():
    class Builtin(SortStrategy):
        def sort(self, data):
            return sorted(data)

    assert Sorter(Builtin()).sort([2, 1]) == [1, 2]
