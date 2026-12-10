"""Задача 13.1 — патерн Singleton."""


class AppConfig:
    """Singleton: єдиний об'єкт налаштувань застосунку.

    Скільки б разів не створювали ``AppConfig()``, повертається той самий
    екземпляр. ``reset()`` очищає налаштування (для тестів).
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            inst = super().__new__(cls)
            inst._data = {}
            cls._instance = inst
        return cls._instance

    def set(self, key, value):
        """Записати значення; ключ має бути непорожнім рядком."""
        if not isinstance(key, str) or not key:
            raise ValueError("key must be a non-empty string")
        self._data[key] = value

    def get(self, key, default=None):
        """Повернути значення або ``default``."""
        return self._data.get(key, default)

    def reset(self):
        """Очистити всі налаштування (використовується в тестах)."""
        self._data.clear()


if __name__ == "__main__":
    a, b = AppConfig(), AppConfig()
    a.set("debug", True)
    print("same object:", a is b, "| debug =", b.get("debug"))
    a.reset()
    print("after reset:", b.get("debug", "unset"))
