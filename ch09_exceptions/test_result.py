import pytest

from ch09_exceptions.result import Result, UnwrapError, parse_int, safe_div


def test_ok_result():
    r = Result.ok(5)
    assert r.is_ok()
    assert r.unwrap() == 5
    assert r.unwrap_or(0) == 5
    assert r.map(lambda x: x * 2).unwrap() == 10


def test_err_result():
    r = Result.err("bad")
    assert not r.is_ok()
    assert r.unwrap_or(7) == 7
    assert r.map(lambda x: x * 2) is r
    with pytest.raises(UnwrapError) as info:
        r.unwrap()
    assert info.value.error == "bad"


def test_safe_div():
    assert safe_div(6, 3).unwrap() == 2
    r = safe_div(1, 0)
    assert not r.is_ok()
    assert isinstance(r.error, ZeroDivisionError)
    assert safe_div(0, 5).unwrap() == 0


def test_parse_int():
    assert parse_int("42").unwrap() == 42
    assert parse_int("-0").unwrap() == 0
    assert isinstance(parse_int("abc").error, ValueError)
    assert not parse_int("").is_ok()
    assert not parse_int(None).is_ok()


def test_map_chain():
    assert parse_int("4").map(lambda x: x + 1).map(str).unwrap() == "5"
