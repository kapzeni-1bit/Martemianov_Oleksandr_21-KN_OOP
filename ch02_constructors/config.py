"""Задача 2.5: клас Config."""


class Config:
    """Налаштування з типовими значеннями на рівні класу."""

    defaults = {"theme": "light", "language": "uk", "debug": False}

    def __init__(self, **settings):
        """Створює конфігурацію з власними налаштуваннями екземпляра."""
        self.settings = dict(settings)

    def get(self, key, fallback=None):
        """Значення екземпляра, інакше типове; якщо немає ніде — ``fallback``."""
        if key in self.settings:
            return self.settings[key]
        return Config.defaults.get(key, fallback)

    def set(self, key, value):
        """Задає налаштування лише для цього екземпляра."""
        if not isinstance(key, str) or not key:
            raise ValueError("ключ має бути непорожнім рядком")
        self.settings[key] = value


if __name__ == "__main__":
    c1 = Config(theme="dark")
    c2 = Config()
    c3 = Config(language="en", debug=True)
    c1.set("language", "pl")
    for c in (c1, c2, c3):
        print(c.get("theme"), c.get("language"), c.get("debug"))
    print(c1.get("unknown", "нема"))
