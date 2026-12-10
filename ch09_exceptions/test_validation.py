import pytest

from ch09_exceptions.validation import ValidationError, collect_errors, validate_user

GOOD = {"name": "Аня", "age": 30, "email": "a@b.c"}


def test_valid_user():
    validate_user(GOOD)
    assert collect_errors(GOOD) == []


def test_first_error_only():
    with pytest.raises(ValidationError) as info:
        validate_user({"name": "", "age": 500, "email": "x"})
    assert info.value.field == "name"


@pytest.mark.parametrize("age,ok", [(0, True), (150, True), (-1, False), (151, False)])
def test_age_boundaries(age, ok):
    data = {**GOOD, "age": age}
    if ok:
        validate_user(data)
    else:
        with pytest.raises(ValidationError) as info:
            validate_user(data)
        assert info.value.field == "age"


def test_collect_all_errors():
    errors = collect_errors({"name": "  ", "age": 200, "email": "abc"})
    assert [e.field for e in errors] == ["name", "age", "email"]


def test_missing_fields_and_bad_types():
    assert [e.field for e in collect_errors({})] == ["name", "age", "email"]
    assert [e.field for e in collect_errors({**GOOD, "age": "30"})] == ["age"]
