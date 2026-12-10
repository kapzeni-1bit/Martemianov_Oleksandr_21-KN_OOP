"""Задача 5.2: ієрархія транспортних засобів."""


class Vehicle:
    """Транспортний засіб: марка, швидкість, кількість коліс."""

    def __init__(self, brand, speed):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("Марка має бути непорожнім рядком")
        if not isinstance(speed, (int, float)) or isinstance(speed, bool) or speed < 0:
            raise ValueError("Швидкість має бути невід'ємним числом")
        self.brand = brand
        self.speed = speed

    def wheels(self):
        """Кількість коліс (у базовому класі невідома — 0)."""
        return 0

    def describe(self):
        """Текстовий опис."""
        return f"{self.brand}, {self.speed} км/год, коліс: {self.wheels()}"


class Car(Vehicle):
    """Легковий автомобіль (4 колеса)."""

    def wheels(self):
        return 4

    def describe(self):
        return "Авто: " + super().describe()


class Bike(Vehicle):
    """Велосипед (2 колеса)."""

    def wheels(self):
        return 2

    def describe(self):
        return "Велосипед: " + super().describe()


class Truck(Vehicle):
    """Вантажівка (6 коліс) з вантажопідйомністю."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)
        if not isinstance(capacity, (int, float)) or isinstance(capacity, bool) or capacity < 0:
            raise ValueError("Вантажопідйомність має бути невід'ємним числом")
        self.capacity = capacity

    def wheels(self):
        return 6

    def describe(self):
        return "Вантажівка: " + super().describe() + f", вантажопідйомність: {self.capacity} т"


if __name__ == "__main__":
    for v in (Car("Toyota", 180), Bike("Giant", 30), Truck("MAN", 90, 20)):
        print(v.describe())
