import pytest

from ch03_encapsulation.email import Email


def test_valid_address_parts():
    e = Email("user@example.com")
    assert e.user == "user"
    assert e.domain == "example.com"
    assert e.address == "user@example.com"


@pytest.mark.parametrize(
    "bad",
    ["", "no-at.com", "a@@b.com", "a@b@c.com", "@b.com", "a@", "a@localhost", "a@.com", "a@b."],
)
def test_invalid_addresses_raise(bad):
    with pytest.raises(ValueError):
        Email(bad)


def test_setter_validates_and_updates_parts():
    e = Email("user@example.com")
    e.address = "other@site.org"
    assert (e.user, e.domain) == ("other", "site.org")
    with pytest.raises(ValueError):
        e.address = "broken"
    assert e.address == "other@site.org"


def test_user_and_domain_read_only():
    e = Email("user@example.com")
    with pytest.raises(AttributeError):
        e.user = "x"
    with pytest.raises(AttributeError):
        e.domain = "x.com"
