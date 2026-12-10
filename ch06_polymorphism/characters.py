"""Задача 6.10: бойова система з полiморфними персонажами."""
import random
from abc import ABC, abstractmethod


class Character(ABC):
    """Персонаж; attack() повертає завдану шкоду."""

    @abstractmethod
    def attack(self) -> int:
        """Виконує атаку, повертає шкоду."""


class Warrior(Character):
    """Воїн: стабільна шкода."""

    def __init__(self, damage: int = 10):
        if damage < 0:
            raise ValueError("Шкода не може бути від'ємною")
        self.damage = damage

    def attack(self):
        return self.damage


class Mage(Character):
    """Маг: заклинання коштує ману; без мани б'є слабо."""

    SPELL_COST = 10
    SPELL_DAMAGE = 25
    WEAK_DAMAGE = 2

    def __init__(self, mana: int = 30):
        if mana < 0:
            raise ValueError("Мана не може бути від'ємною")
        self.mana = mana

    def attack(self):
        if self.mana >= self.SPELL_COST:
            self.mana -= self.SPELL_COST
            return self.SPELL_DAMAGE
        return self.WEAK_DAMAGE


class Archer(Character):
    """Лучник: промах визначає функція-«кубик» dice() -> число у [0, 1)."""

    MISS_CHANCE = 0.3

    def __init__(self, dice=random.random, damage: int = 8):
        self.dice = dice
        self.damage = damage

    def attack(self):
        return 0 if self.dice() < self.MISS_CHANCE else self.damage


def battle(team, hp: int, max_rounds: int = 1000) -> int:
    """Кількість раундів, потрібних команді, щоб знищити ворога з hp здоров'я."""
    team = list(team)
    if not team:
        raise ValueError("Команда порожня")
    if hp <= 0:
        return 0
    rounds = 0
    while hp > 0:
        if rounds >= max_rounds:
            raise RuntimeError("Бій не завершився")
        hp -= sum(c.attack() for c in team)
        rounds += 1
    return rounds


if __name__ == "__main__":
    team = [Warrior(), Mage(), Archer(dice=lambda: 0.9)]
    print("Раундів:", battle(team, 100))
