"""Задача 11.10 (SOLID): абстракції та сервіс реєстрації.

Сервіс залежить тільки від абстракцій (D), робить одну справу (S),
нові правила додаються новими Validator без змін сервісу (O),
усі Validator взаємозамінні за контрактом validate() -> list[str] (L),
інтерфейси вузькі (I).
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    username: str
    email: str
    password: str


class ValidationError(Exception):
    def __init__(self, errors: list[str]):
        super().__init__("; ".join(errors))
        self.errors = list(errors)


class Validator(ABC):
    @abstractmethod
    def validate(self, user: User) -> list[str]:
        """Повертає список помилок (порожній — усе гаразд)."""


class UserRepository(ABC):
    @abstractmethod
    def save(self, user: User) -> None: ...

    @abstractmethod
    def exists(self, username: str) -> bool: ...


class Notifier(ABC):
    @abstractmethod
    def send(self, user: User, message: str) -> None: ...


class RegistrationService:
    def __init__(self, validators: list[Validator], repo: UserRepository, notifier: Notifier):
        for v in validators:
            if not isinstance(v, Validator):
                raise TypeError("Усі правила мають бути Validator")
        if not isinstance(repo, UserRepository):
            raise TypeError("repo має бути UserRepository")
        if not isinstance(notifier, Notifier):
            raise TypeError("notifier має бути Notifier")
        self._validators = list(validators)
        self._repo = repo
        self._notifier = notifier

    def register(self, user: User) -> None:
        if not isinstance(user, User):
            raise TypeError("Очікується User")
        errors: list[str] = []
        for validator in self._validators:
            errors.extend(validator.validate(user))
        if errors:
            raise ValidationError(errors)
        self._repo.save(user)
        self._notifier.send(user, f"Вітаємо, {user.username}!")


if __name__ == "__main__":
    # Беремо класи з пакетного модуля, а не з __main__, щоб isinstance працював.
    from ch11_uml_solid.registration import (
        RegistrationService,
        User,
        ValidationError,
    )
    from ch11_uml_solid.registration_impl import (
        EmailValidator,
        FakeNotifier,
        InMemoryUserRepository,
        PasswordValidator,
        UniqueUsernameValidator,
    )

    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    svc = RegistrationService(
        [EmailValidator(), PasswordValidator(8), UniqueUsernameValidator(repo)], repo, notifier)
    svc.register(User("anna", "anna@mail.com", "secret123"))
    print(notifier.sent)
    try:
        svc.register(User("anna", "bad", "x"))
    except ValidationError as e:
        print("Помилки:", e.errors)
