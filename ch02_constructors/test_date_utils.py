import pytest

from ch02_constructors.date_utils import Date


def test_from_string():
    d = Date.from_string("2024-02-29")
    assert (d.year, d.month, d.day) == (2024, 2, 29)
    assert str(d) == "2024-02-29"


def test_is_leap():
    assert Date.is_leap(2000)
    assert Date.is_leap(2024)
    assert not Date.is_leap(1900)
    assert not Date.is_leap(2023)


def test_days_in_month():
    assert Date(2024, 2, 1).days_in_month() == 29
    assert Date(2023, 2, 1).days_in_month() == 28
    assert Date(2023, 12, 31).days_in_month() == 31
    assert Date(2023, 4, 30).days_in_month() == 30


def test_invalid_dates():
    with pytest.raises(ValueError):
        Date(2023, 2, 29)
    with pytest.raises(ValueError):
        Date(2023, 13, 1)
    with pytest.raises(ValueError):
        Date(2023, 1, 0)
    with pytest.raises(TypeError):
        Date("2023", 1, 1)


@pytest.mark.parametrize("s", ["2024/01/01", "abc", "2024-01", "2024-1-x", ""])
def test_invalid_strings(s):
    with pytest.raises(ValueError):
        Date.from_string(s)
