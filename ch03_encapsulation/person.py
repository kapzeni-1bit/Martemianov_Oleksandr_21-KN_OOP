"""Задача 3.3: людина з валідацією імені та віку."""


class Person:
    """Людина: ім'я (непорожнє) і вік (0..150)."""

    def __init__(self, name, age):
        """Створює людину з перевіркою даних."""
        self.name = name
        self.age = age

    @property
    def name(self):
        """Ім'я без пробілів по краях."""
        return self._name

    @name.setter
    def name(self, value):
        """Встановлює ім'я; порожнє заборонено."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def age(self):
        """Вік у роках."""
        return self._age

    @age.setter
    def age(self, value):
        """Встановлює вік у межах 0..150."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Вік має бути цілим числом")
        if not 0 <= value <= 150:
            raise ValueError("Вік має бути в межах 0..150")
        self._age = value

    @property
    def is_adult(self):
        """True, якщо вік >= 18 (лише читання)."""
        return self._age >= 18


if __name__ == "__main__":
    p = Person("  Іван ", 17)
    print(repr(p.name), p.age, p.is_adult)
    p.age = 18
    print(p.is_adult)
    try:
        p.age = 200
    except ValueError as e:
        print("Помилка:", e)
