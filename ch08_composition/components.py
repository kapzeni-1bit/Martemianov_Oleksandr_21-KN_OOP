"""Задача 8.8: компонентна модель."""


class Health:
    def __init__(self, hp):
        if hp <= 0:
            raise ValueError("hp must be positive")
        self._hp = hp

    @property
    def hp(self):
        return self._hp

    @property
    def alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        if amount < 0:
            raise ValueError("damage must be non-negative")
        self._hp = max(0, self._hp - amount)


class Mover:
    def __init__(self, speed):
        if speed < 0:
            raise ValueError("speed must be non-negative")
        self.speed = speed
        self._x = 0

    @property
    def x(self):
        return self._x

    def move(self, dx):
        self._x += dx


class Attacker:
    def __init__(self, damage):
        if damage < 0:
            raise ValueError("damage must be non-negative")
        self.damage = damage


class Entity:
    """Сутність. Зв'язок: КОМПОЗИЦІЯ — набір компонентів належить сутності
    (по одному компоненту кожного типу); зовнішній словник недоступний."""

    def __init__(self, *components):
        self._components = {}
        for c in components:
            if type(c) in self._components:
                raise ValueError(f"duplicate component {type(c).__name__}")
            self._components[type(c)] = c

    def has(self, kind):
        return kind in self._components

    def get(self, kind):
        if kind not in self._components:
            raise LookupError(f"no component {kind.__name__}")
        return self._components[kind]


def Orc():
    return Entity(Health(100), Mover(3), Attacker(15))


def Tower():
    return Entity(Health(300), Attacker(25))


def Rock():
    return Entity(Health(50))


def attack(a, b):
    """a має Attacker, b — Health; інакше TypeError."""
    if not a.has(Attacker):
        raise TypeError("attacker has no Attacker component")
    if not b.has(Health):
        raise TypeError("target has no Health component")
    b.get(Health).take_damage(a.get(Attacker).damage)


if __name__ == "__main__":
    orc, tower, rock = Orc(), Tower(), Rock()
    attack(tower, orc)
    print("Orc hp:", orc.get(Health).hp)
