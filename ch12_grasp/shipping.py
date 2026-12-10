"""Задача 12.4 — Low Coupling (GRASP)."""


class City:
    """Місто."""

    def __init__(self, name):
        """Створює місто."""
        self._name = name

    def name(self):
        """Повертає назву міста."""
        return self._name


class Address:
    """Адреса; делегує назву міста."""

    def __init__(self, street, city):
        """Створює адресу."""
        self._street = street
        self._city = city

    def city_name(self):
        """Повертає назву міста адреси."""
        return self._city.name()


class Customer:
    """Клієнт. Low Coupling: ховає ланцюжок Address → City за
    делегатом `city_name()`, щоб клієнти класу не знали про глибину."""

    def __init__(self, name, address):
        """Створює клієнта з адресою."""
        self._name = name
        self._address = address

    def city_name(self):
        """Повертає місто клієнта (делегат)."""
        return self._address.city_name()


class Shipping:
    """Доставка. Low Coupling: залежить лише від `city_name()` будь-якого
    об'єкта, нічого не знає про Address і City."""

    def __init__(self, tariffs, default=100):
        """Приймає тарифи {місто: ціна} і ціну за замовчуванням."""
        self._tariffs = dict(tariffs)
        self._default = default

    def cost(self, customer):
        """Повертає вартість доставки до міста об'єкта."""
        return self._tariffs.get(customer.city_name(), self._default)


if __name__ == "__main__":
    ship = Shipping({"Київ": 50})
    c = Customer("Оля", Address("Хрещатик 1", City("Київ")))
    print(ship.cost(c))
