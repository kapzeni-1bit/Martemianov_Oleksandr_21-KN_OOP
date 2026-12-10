"""Тести для rates.py."""
import pytest

from ch12_grasp.rates import CachedRates, FixedRates, Money


def table():
    return {("USD", "UAH"): 40.0}


def test_convert_fixed():
    m = Money(10, "USD").convert("UAH", FixedRates(table()))
    assert (m.amount(), m.currency()) == (400.0, "UAH")


def test_cache_counts_source_calls():
    p = CachedRates(FixedRates(table()))
    for _ in range(3):
        Money(1, "USD").convert("UAH", p)
    assert p.source_calls() == 1
    assert Money(5, "USD").convert("UAH", p).amount() == 200.0


def test_same_currency_and_unknown():
    assert Money(7, "USD").convert("USD", FixedRates({})).amount() == 7
    with pytest.raises(ValueError):
        Money(1, "USD").convert("EUR", CachedRates(FixedRates({})))
