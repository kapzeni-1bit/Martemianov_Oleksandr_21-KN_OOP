"""Задача 2.8: клас Person."""


class Person:
    """Особа з ім'ям та прізвищем."""

    def __init__(self, first_name, last_name):
        """Створює особу.

        :raises TypeError: якщо аргументи не рядки
        :raises ValueError: якщо ім'я або прізвище порожні
        """
        for v in (first_name, last_name):
            if not isinstance(v, str):
                raise TypeError("ім'я та прізвище мають бути рядками")
            if not v.strip():
                raise ValueError("ім'я та прізвище не можуть бути порожніми")
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()

    @classmethod
    def from_full_name(cls, full_name):
        """Створює особу з рядка «Ім'я Прізвище».

        :raises ValueError: якщо в рядку не рівно два слова
        """
        if not isinstance(full_name, str):
            raise TypeError("очікується рядок")
        parts = full_name.split()
        if len(parts) != 2:
            raise ValueError("очікується формат «Ім'я Прізвище»")
        return cls(parts[0], parts[1])

    def full_name(self):
        """Повне ім'я: «Ім'я Прізвище»."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Ініціали, напр. «І.К.»."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."


if __name__ == "__main__":
    p1 = Person("Іван", "Коваль")
    p2 = Person.from_full_name("Марія Шевченко")
    p3 = Person.from_full_name("  Олег   Бондар ")
    for p in (p1, p2, p3):
        print(p.full_name(), p.initials())
