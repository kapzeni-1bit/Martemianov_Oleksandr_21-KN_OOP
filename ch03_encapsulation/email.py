"""Задача 3.10: електронна адреса з валідацією."""


class Email:
    """Email-адреса: одна '@', непорожні частини, крапка в домені."""

    def __init__(self, address):
        """Створює адресу з перевіркою."""
        self.address = address

    @property
    def address(self):
        """Повна адреса."""
        return self._address

    @address.setter
    def address(self, value):
        """Встановлює адресу після валідації."""
        if not isinstance(value, str) or value.count("@") != 1:
            raise ValueError("Адреса має містити рівно одну '@'")
        user, domain = value.split("@")
        if not user or not domain:
            raise ValueError("Частини до і після '@' не можуть бути порожніми")
        if "." not in domain or domain.startswith(".") or domain.endswith("."):
            raise ValueError("Домен має містити крапку всередині")
        self._address = value
        self._user = user
        self._domain = domain

    @property
    def user(self):
        """Частина до '@' (лише читання)."""
        return self._user

    @property
    def domain(self):
        """Частина після '@' (лише читання)."""
        return self._domain


if __name__ == "__main__":
    e = Email("user@example.com")
    print(e.address, e.user, e.domain)
    try:
        Email("bad@address")
    except ValueError as err:
        print("Помилка:", err)
