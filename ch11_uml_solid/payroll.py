"""Задача 11.9 (S + O): рефакторинг «божественного» Employee."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from ch11_uml_solid.payroll_io import EmployeeRepository, PayslipFormatter


class GodEmployee:
    """«Поганий» код: зарплата, збереження і друк в одному класі."""

    def __init__(self, name, position, base):
        self.name, self.position, self.base = name, position, base
        self.saved = []

    def salary(self):
        if self.position == "developer":
            return self.base * 1.2
        elif self.position == "manager":
            return self.base * 1.5
        elif self.position == "intern":
            return self.base * 0.5
        raise ValueError(f"Невідома посада: {self.position}")

    def save(self):
        self.saved.append((self.name, self.position, self.salary()))

    def payslip(self):
        return f"Розрахунковий лист: {self.name} ({self.position}) — {self.salary():.2f}"


@dataclass(frozen=True)
class Employee:
    """Тільки дані."""
    name: str
    position: str
    base: float

    def __post_init__(self):
        if not self.name:
            raise ValueError("name не може бути порожнім")
        if self.base < 0:
            raise ValueError("base не може бути від'ємним")


class SalaryStrategy(ABC):
    @abstractmethod
    def calculate(self, base: float) -> float: ...


class DeveloperSalary(SalaryStrategy):
    def calculate(self, base: float) -> float:
        return base * 1.2


class ManagerSalary(SalaryStrategy):
    def calculate(self, base: float) -> float:
        return base * 1.5


class InternSalary(SalaryStrategy):
    def calculate(self, base: float) -> float:
        return base * 0.5


def default_strategies() -> dict[str, SalaryStrategy]:
    return {
        "developer": DeveloperSalary(),
        "manager": ManagerSalary(),
        "intern": InternSalary(),
    }


class Payroll:
    """Оркеструє стратегії, репозиторій і форматувальник."""

    def __init__(self, strategies: dict[str, SalaryStrategy],
                 repository: EmployeeRepository, formatter: PayslipFormatter):
        self._strategies = dict(strategies)
        self._repository = repository
        self._formatter = formatter

    def salary_of(self, employee: Employee) -> float:
        try:
            strategy = self._strategies[employee.position]
        except KeyError:
            raise ValueError(f"Невідома посада: {employee.position}") from None
        return strategy.calculate(employee.base)

    def run(self, employee: Employee) -> str:
        if not isinstance(employee, Employee):
            raise TypeError("Очікується Employee")
        salary = self.salary_of(employee)
        self._repository.save(employee.name, employee.position, salary)
        return self._formatter.format(employee.name, employee.position, salary)


if __name__ == "__main__":
    from ch11_uml_solid.payroll_io import InMemoryEmployeeRepository, TextPayslipFormatter

    repo = InMemoryEmployeeRepository()
    payroll = Payroll(default_strategies(), repo, TextPayslipFormatter())
    print(payroll.run(Employee("Анна", "developer", 1000)))
    print(repo.rows)
