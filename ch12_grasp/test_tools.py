"""Тести для tools.py."""
import pytest

from ch12_grasp.tools import Calendar, Stats, TextTools


def test_stats():
    assert Stats.mean([1, 2, 3]) == 2
    assert Stats.median([3, 1, 2]) == 2
    assert Stats.median([1, 2, 3, 4]) == 2.5
    with pytest.raises(ValueError):
        Stats.mean([])
    with pytest.raises(ValueError):
        Stats.median([])


def test_text():
    assert TextTools.slugify("  Hello, World! ") == "hello-world"
    assert TextTools.word_count("a b  c") == 3
    assert TextTools.word_count("") == 0


def test_calendar():
    assert Calendar.is_leap(2024) and not Calendar.is_leap(1900)
    assert Calendar.is_leap(2000)
    assert Calendar.days_in_month(2024, 2) == 29
    assert Calendar.days_in_month(2023, 2) == 28
    assert Calendar.days_in_month(2023, 4) == 30
    with pytest.raises(ValueError):
        Calendar.days_in_month(2023, 13)
