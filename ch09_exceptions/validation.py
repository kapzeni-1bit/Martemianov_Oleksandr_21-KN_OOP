"""Задача 9.2: валідація даних користувача."""


class ValidationError(Exception):
    """Помилка валідації; field — назва поля, message — опис проблеми."""

    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def _check_name(data):
    """Повертає ValidationError для імені або None."""
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return ValidationError("name", "ім'я не може бути порожнім")
    return None


def _check_age(data):
    """Повертає ValidationError для віку або None."""
    age = data.get("age")
    if isinstance(age, bool) or not isinstance(age, int):
        return ValidationError("age", "вік має бути цілим числом")
    if not 0 <= age <= 150:
        return ValidationError("age", "вік має бути в межах 0..150")
    return None


def _check_email(data):
    """Повертає ValidationError для email або None."""
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        return ValidationError("email", "email має містити '@'")
    return None


_CHECKS = (_check_name, _check_age, _check_email)


def validate_user(data):
    """Кидає ValidationError на першому проблемному полі."""
    for check in _CHECKS:
        error = check(data)
        if error is not None:
            raise error


def collect_errors(data):
    """Повертає список усіх ValidationError (порожній, якщо дані коректні)."""
    return [e for e in (check(data) for check in _CHECKS) if e is not None]


if __name__ == "__main__":
    bad = {"name": "", "age": 200, "email": "abc"}
    try:
        validate_user(bad)
    except ValidationError as e:
        print("Перша помилка:", e)
    for err in collect_errors(bad):
        print("-", err)
