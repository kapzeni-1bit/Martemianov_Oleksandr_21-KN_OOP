"""Задача 11.10: конкретні правила, репозиторій і сповіщувач (фейки)."""
import re

from ch11_uml_solid.registration import Notifier, User, UserRepository, Validator


class EmailValidator(Validator):
    _PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    def validate(self, user: User) -> list[str]:
        if not self._PATTERN.match(user.email or ""):
            return ["Некоректний email"]
        return []


class PasswordValidator(Validator):
    def __init__(self, min_length: int = 8):
        if min_length < 1:
            raise ValueError("min_length має бути >= 1")
        self.min_length = min_length

    def validate(self, user: User) -> list[str]:
        if len(user.password or "") < self.min_length:
            return [f"Пароль закороткий (мін. {self.min_length})"]
        return []


class UniqueUsernameValidator(Validator):
    def __init__(self, repo: UserRepository):
        self._repo = repo

    def validate(self, user: User) -> list[str]:
        if not user.username:
            return ["Порожнє ім'я користувача"]
        if self._repo.exists(user.username):
            return ["Ім'я користувача вже зайняте"]
        return []


class InMemoryUserRepository(UserRepository):
    def __init__(self):
        self.users: dict[str, User] = {}

    def save(self, user: User) -> None:
        self.users[user.username] = user

    def exists(self, username: str) -> bool:
        return username in self.users


class FakeNotifier(Notifier):
    def __init__(self):
        self.sent: list[tuple[str, str]] = []

    def send(self, user: User, message: str) -> None:
        self.sent.append((user.username, message))


if __name__ == "__main__":
    print(EmailValidator().validate(User("a", "x", "y")))
