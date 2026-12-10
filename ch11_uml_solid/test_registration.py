"""Тести до задачі 11.10 (на фейках)."""
import pytest

from ch11_uml_solid.registration import (
    Notifier,
    RegistrationService,
    User,
    UserRepository,
    ValidationError,
    Validator,
)
from ch11_uml_solid.registration_impl import (
    EmailValidator,
    FakeNotifier,
    InMemoryUserRepository,
    PasswordValidator,
    UniqueUsernameValidator,
)

GOOD = User("anna", "anna@mail.com", "secret123")


def make(extra=()):
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    validators = [EmailValidator(), PasswordValidator(8), UniqueUsernameValidator(repo), *extra]
    return RegistrationService(validators, repo, notifier), repo, notifier


def test_successful_registration():
    svc, repo, notifier = make()
    svc.register(GOOD)
    assert repo.users["anna"] == GOOD
    assert notifier.sent == [("anna", "Вітаємо, anna!")]


def test_invalid_user_collects_all_errors_and_saves_nothing():
    svc, repo, notifier = make()
    with pytest.raises(ValidationError) as exc:
        svc.register(User("bob", "bad-email", "123"))
    assert len(exc.value.errors) == 2
    assert repo.users == {}
    assert notifier.sent == []


def test_duplicate_username():
    svc, _, _ = make()
    svc.register(GOOD)
    with pytest.raises(ValidationError) as exc:
        svc.register(GOOD)
    assert "зайняте" in exc.value.errors[0]


def test_new_rule_added_without_changing_service():
    class NoAdminValidator(Validator):
        def validate(self, user):
            return ["Заборонене ім'я"] if user.username == "admin" else []

    svc, repo, _ = make([NoAdminValidator()])
    with pytest.raises(ValidationError):
        svc.register(User("admin", "a@b.cc", "longpassword"))
    svc.register(GOOD)
    assert "anna" in repo.users


def test_no_validators_allows_anything():
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    svc = RegistrationService([], repo, notifier)
    svc.register(User("x", "bad", ""))
    assert repo.exists("x")


def test_dependencies_must_be_abstractions():
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    with pytest.raises(TypeError):
        RegistrationService(["rule"], repo, notifier)
    with pytest.raises(TypeError):
        RegistrationService([], object(), notifier)
    with pytest.raises(TypeError):
        RegistrationService([], repo, object())
    svc = RegistrationService([], repo, notifier)
    with pytest.raises(TypeError):
        svc.register("anna")


def test_fakes_follow_abstractions_and_bad_param():
    assert isinstance(InMemoryUserRepository(), UserRepository)
    assert isinstance(FakeNotifier(), Notifier)
    with pytest.raises(ValueError):
        PasswordValidator(0)
    assert UniqueUsernameValidator(InMemoryUserRepository()).validate(User("", "a@b.cc", "x"))
