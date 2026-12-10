"""Задача 9.10: шари застосунку та пакетна обробка помилок."""


class LayerError(Exception):
    """Спільний базовий виняток для шарів."""


class NotFoundError(LayerError):
    """Запис не знайдено в репозиторії; id — шуканий ідентифікатор."""

    def __init__(self, id):
        self.id = id
        super().__init__(f"Запис {id!r} не знайдено")


class UserNotFoundError(LayerError):
    """Користувача не знайдено; user_id — ідентифікатор."""

    def __init__(self, user_id):
        self.user_id = user_id
        super().__init__(f"Користувача {user_id!r} не знайдено")


class BatchError(LayerError):
    """Пакетна обробка завершилась з помилками; errors — список (елемент, виняток)."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"{len(self.errors)} елемент(ів) не оброблено")


class Repository:
    """Сховище записів за id."""

    def __init__(self, records=None):
        self._records = dict(records) if records else {}

    def get(self, id):
        """Повертає запис або кидає NotFoundError."""
        try:
            return self._records[id]
        except KeyError:
            raise NotFoundError(id) from None


class UserService:
    """Сервіс користувачів поверх Repository."""

    def __init__(self, repo):
        self.repo = repo

    def get_user(self, user_id):
        """Повертає користувача; NotFoundError → UserNotFoundError з ланцюжком."""
        try:
            return self.repo.get(user_id)
        except NotFoundError as e:
            raise UserNotFoundError(user_id) from e


def process_all(items, fn):
    """Обробляє всі елементи; якщо були помилки — кидає BatchError в кінці."""
    results, errors = [], []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as e:
            errors.append((item, e))
    if errors:
        raise BatchError(errors)
    return results


if __name__ == "__main__":
    svc = UserService(Repository({1: "Аня"}))
    print(svc.get_user(1))
    try:
        svc.get_user(2)
    except UserNotFoundError as e:
        print(e, "| cause:", repr(e.__cause__))
    try:
        process_all([1, 0, 2, 0], lambda x: 10 / x)
    except BatchError as e:
        print(e, e.errors)
