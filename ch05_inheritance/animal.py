"""Задача 5.1: ієрархія тварин."""


class Animal:
    """Базова тварина з ім'ям; `speak()` перевизначається нащадками."""

    sound = "..."

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я має бути непорожнім рядком")
        self.name = name

    def speak(self):
        """Повертає звук тварини."""
        return self.sound

    def intro(self):
        """Представлення: використовує speak() нащадка (поліморфізм)."""
        return f"{self.name} каже: {self.speak()}"


class Dog(Animal):
    """Собака."""

    def speak(self):
        return "Гав!"


class Cat(Animal):
    """Кішка."""

    def speak(self):
        return "Няв!"


class Cow(Animal):
    """Корова."""

    def speak(self):
        return "Му-у!"


if __name__ == "__main__":
    for a in (Dog("Рекс"), Cat("Мурка"), Cow("Зорька"), Animal("Хтось")):
        print(a.intro())
