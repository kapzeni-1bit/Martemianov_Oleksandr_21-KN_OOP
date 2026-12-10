"""Задача 3.4: пароль, що зберігається лише як хеш."""

import hashlib
import hmac
import os


class Password:
    """Зберігає сіль і хеш пароля; відновити пароль неможливо."""

    MIN_LENGTH = 8

    def __init__(self, initial):
        """Створює пароль (мін. 8 символів)."""
        self._salt = b""
        self._hash = b""
        self.set(initial)

    @staticmethod
    def _make_hash(password, salt):
        """Повертає PBKDF2-хеш пароля з сіллю."""
        return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)

    def set(self, new):
        """Встановлює новий пароль (мін. 8 символів)."""
        if not isinstance(new, str) or len(new) < self.MIN_LENGTH:
            raise ValueError("Пароль має містити щонайменше 8 символів")
        self._salt = os.urandom(16)
        self._hash = self._make_hash(new, self._salt)

    def check(self, candidate):
        """Перевіряє, чи збігається кандидат із паролем."""
        if not isinstance(candidate, str):
            return False
        return hmac.compare_digest(self._hash, self._make_hash(candidate, self._salt))


if __name__ == "__main__":
    pw = Password("secret123")
    print(pw.check("secret123"), pw.check("wrong"))
    pw.set("newpassword")
    print(pw.check("secret123"), pw.check("newpassword"))
    try:
        pw.set("short")
    except ValueError as e:
        print("Помилка:", e)
