import pytest

from ch03_encapsulation.password import Password


def test_check_correct_and_wrong():
    pw = Password("secret123")
    assert pw.check("secret123") is True
    assert pw.check("secret124") is False


def test_min_length_boundary():
    assert Password("12345678").check("12345678")
    with pytest.raises(ValueError):
        Password("1234567")


def test_set_changes_password():
    pw = Password("secret123")
    pw.set("another-pass")
    assert not pw.check("secret123")
    assert pw.check("another-pass")


def test_set_too_short_keeps_old():
    pw = Password("secret123")
    with pytest.raises(ValueError):
        pw.set("short")
    assert pw.check("secret123")


def test_plain_password_not_stored():
    pw = Password("secret123")
    for value in vars(pw).values():
        assert value != "secret123"
        assert b"secret123" != value
    assert not hasattr(pw, "password")
