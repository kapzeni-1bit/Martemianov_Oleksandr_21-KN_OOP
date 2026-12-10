"""Задача 7.9: система плагінів."""
from abc import ABC, abstractmethod


class Plugin(ABC):
    """Плагін: ім'я та перетворення даних."""

    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def run(self, data): ...


class Upper(Plugin):
    @property
    def name(self):
        return "upper"

    def run(self, data):
        return data.upper()


class Exclaim(Plugin):
    @property
    def name(self):
        return "exclaim"

    def run(self, data):
        return data + "!"


class PluginManager:
    """Реєструє лише підкласи Plugin і застосовує їх по черзі."""

    def __init__(self):
        self._plugins = []

    def register(self, cls):
        if not (isinstance(cls, type) and issubclass(cls, Plugin)):
            raise TypeError("Можна реєструвати лише підкласи Plugin")
        self._plugins.append(cls())

    @property
    def names(self) -> list:
        return [p.name for p in self._plugins]

    def run_all(self, data):
        for p in self._plugins:
            data = p.run(data)
        return data


if __name__ == "__main__":
    m = PluginManager()
    m.register(Upper)
    m.register(Exclaim)
    print(m.names, m.run_all("hello"))
