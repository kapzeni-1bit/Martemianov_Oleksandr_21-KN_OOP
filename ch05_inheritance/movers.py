"""Задача 5.7: множинне успадкування та MRO з кооперативним super()."""


class Mover:
    """Кінець ланцюжка: порожній список способів пересування."""

    def move(self):
        return []


class Flyer(Mover):
    """Літає."""

    def move(self):
        return ["летить"] + super().move()


class Swimmer(Mover):
    """Плаває."""

    def move(self):
        return ["пливе"] + super().move()


class Walker(Mover):
    """Ходить."""

    def move(self):
        return ["іде"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: вміє все; move() збирає всі способи за MRO."""


if __name__ == "__main__":
    print("MRO:", " -> ".join(c.__name__ for c in Duck.__mro__))
    print(Duck().move())
