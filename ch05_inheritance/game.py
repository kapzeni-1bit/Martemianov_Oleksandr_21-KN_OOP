"""Задача 5.10: предмети гри та інвентар."""


def _non_negative(value, label):
    if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{label} має бути невід'ємним числом")
    return value


class Item:
    """Предмет: назва та вага."""

    def __init__(self, name, weight):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        self.name = name
        self.weight = _non_negative(weight, "Вага")

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, {self.weight})"


class Weapon(Item):
    """Зброя зі шкодою."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        self.damage = _non_negative(damage, "Шкода")


class Potion(Item):
    """Зілля з лікуванням."""

    def __init__(self, name, weight, heal):
        super().__init__(name, weight)
        self.heal = _non_negative(heal, "Лікування")


class Armor(Item):
    """Броня із захистом."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        self.defense = _non_negative(defense, "Захист")


class Inventory:
    """Інвентар предметів."""

    def __init__(self):
        self.items = []

    def add(self, item):
        if not isinstance(item, Item):
            raise TypeError("Можна додавати лише Item")
        self.items.append(item)

    def total_weight(self):
        return sum(i.weight for i in self.items)

    def of_type(self, cls):
        """Усі предмети заданого класу (включно з нащадками)."""
        return [i for i in self.items if isinstance(i, cls)]

    def strongest_weapon(self):
        """Зброя з найбільшою шкодою або None."""
        weapons = self.of_type(Weapon)
        return max(weapons, key=lambda w: w.damage) if weapons else None


if __name__ == "__main__":
    inv = Inventory()
    inv.add(Weapon("Меч", 5, 30))
    inv.add(Weapon("Лук", 2, 20))
    inv.add(Potion("Зілля", 0.5, 50))
    inv.add(Armor("Щит", 8, 15))
    print("Вага:", inv.total_weight())
    print("Зілля:", inv.of_type(Potion))
    print("Найсильніша:", inv.strongest_weapon())
