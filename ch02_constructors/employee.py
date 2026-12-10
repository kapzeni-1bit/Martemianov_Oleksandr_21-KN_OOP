"""Задача 2.1: клас Employee."""


class Employee:
    """Працівник з іменем і зарплатою.

    Атрибут класу ``count`` рахує кількість створених об'єктів.
    """

    count = 0

    def __init__(self, name, salary=10000):
        """Створює працівника.

        :param name: ім'я (непорожній рядок)
        :param salary: зарплата (число >= 0), за замовчуванням 10000
        :raises TypeError: якщо name не рядок або salary не число
        :raises ValueError: якщо name порожнє або salary від'ємна
        """
        if not isinstance(name, str):
            raise TypeError("name має бути рядком")
        if not name.strip():
            raise ValueError("name не може бути порожнім")
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("salary має бути числом")
        if salary < 0:
            raise ValueError("salary не може бути від'ємною")
        self.name = name
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent):
        """Підвищує зарплату на ``percent`` відсотків і повертає нову суму.

        :raises TypeError: якщо percent не число
        :raises ValueError: якщо percent від'ємний
        """
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("percent має бути числом")
        if percent < 0:
            raise ValueError("percent не може бути від'ємним")
        self.salary = self.salary * (1 + percent / 100)
        return self.salary

    def __repr__(self):
        return f"Employee({self.name!r}, {self.salary})"


if __name__ == "__main__":
    e1 = Employee("Іван")
    e2 = Employee("Марія", 20000)
    e3 = Employee("Петро", 15000)
    e2.raise_salary(10)
    print(e1, e2, e3)
    print("Створено працівників:", Employee.count)
