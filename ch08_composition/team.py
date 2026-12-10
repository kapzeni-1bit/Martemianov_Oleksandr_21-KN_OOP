"""Задача 8.4: агрегація «багато до багатьох» Employee і Team."""


class Employee:
    """Працівник; може входити в кілька команд. Зв'язок: АГРЕГАЦІЯ."""

    def __init__(self, name, salary):
        if not isinstance(name, str) or not name:
            raise ValueError("name must be a non-empty string")
        if not isinstance(salary, (int, float)) or isinstance(salary, bool) or salary < 0:
            raise ValueError("salary must be a non-negative number")
        self.name = name
        self.salary = salary
        self._teams = []

    @property
    def teams(self):
        return tuple(self._teams)


class Team:
    """Команда. Зв'язок: АГРЕГАЦІЯ — працівники існують незалежно;
    add_member/remove_member підтримують обидва боки зв'язку."""

    def __init__(self, name):
        self.name = name
        self._members = []

    @property
    def members(self):
        return tuple(self._members)

    def add_member(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("employee must be an Employee")
        if employee in self._members:
            return
        self._members.append(employee)
        employee._teams.append(self)

    def remove_member(self, employee):
        if employee not in self._members:
            raise LookupError("not a member")
        self._members.remove(employee)
        employee._teams.remove(self)

    def total_salary(self):
        return sum(e.salary for e in self._members)


if __name__ == "__main__":
    a, b = Employee("Ann", 1000), Employee("Bob", 1500)
    t1, t2 = Team("dev"), Team("qa")
    t1.add_member(a)
    t1.add_member(b)
    t2.add_member(a)
    print(t1.total_salary(), [t.name for t in a.teams])
