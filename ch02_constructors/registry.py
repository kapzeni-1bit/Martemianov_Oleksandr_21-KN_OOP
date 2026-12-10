"""Задача 2.10: клас Registry."""


class Registry:
    """Об'єкт з ім'ям; усі створені екземпляри зберігаються на рівні класу."""

    _instances = []

    def __init__(self, name):
        """Створює об'єкт і реєструє його.

        :raises TypeError: якщо name не рядок
        :raises ValueError: якщо name порожнє
        """
        if not isinstance(name, str):
            raise TypeError("name має бути рядком")
        if not name.strip():
            raise ValueError("name не може бути порожнім")
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls):
        """Список усіх екземплярів (копія)."""
        return list(cls._instances)

    @classmethod
    def find(cls, name):
        """Перший екземпляр з таким ім'ям або None."""
        for obj in cls._instances:
            if obj.name == name:
                return obj
        return None

    @classmethod
    def clear(cls):
        """Очищає реєстр."""
        cls._instances.clear()

    def __repr__(self):
        return f"Registry({self.name!r})"


if __name__ == "__main__":
    Registry.clear()
    a, b, c = Registry("a"), Registry("b"), Registry("c")
    print(Registry.all())
    print(Registry.find("b"), Registry.find("z"))
    Registry.clear()
    print(Registry.all())
