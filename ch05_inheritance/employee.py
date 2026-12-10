"""Задача 5.3: працівники та фонд оплати праці."""


class Employee:
    """Працівник: ім'я та ставка; `pay()` повертає виплату."""

    def __init__(self, name, rate):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я має бути непорожнім рядком")
        if not isinstance(rate, (int, float)) or isinstance(rate, bool) or rate < 0:
            raise ValueError("Ставка має бути невід'ємним числом")
        self.name = name
        self.rate = rate

    def pay(self):
        """Базова виплата — ставка."""
        return self.rate


class Manager(Employee):
    """Менеджер: ставка + бонус."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)
        if not isinstance(bonus, (int, float)) or isinstance(bonus, bool) or bonus < 0:
            raise ValueError("Бонус має бути невід'ємним числом")
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: ставка + надбавка за рівень (level * extra)."""

    def __init__(self, name, rate, level, extra=100):
        super().__init__(name, rate)
        if not isinstance(level, int) or isinstance(level, bool) or level < 0:
            raise ValueError("Рівень має бути невід'ємним цілим")
        self.level = level
        self.extra = extra

    def pay(self):
        return super().pay() + self.level * self.extra


def total_payroll(employees):
    """Сума виплат усім працівникам зі списку."""
    total = 0
    for e in employees:
        if not isinstance(e, Employee):
            raise TypeError("Очікується список Employee")
        total += e.pay()
    return total


if __name__ == "__main__":
    staff = [Employee("Іван", 1000), Manager("Ольга", 2000, 500), Developer("Петро", 1500, 3)]
    for e in staff:
        print(e.name, e.pay())
    print("Разом:", total_payroll(staff))
