"""Задача 11.9: репозиторій та форматувальник розрахункового листа."""
from abc import ABC, abstractmethod


class EmployeeRepository(ABC):
    @abstractmethod
    def save(self, name: str, position: str, salary: float) -> None: ...


class InMemoryEmployeeRepository(EmployeeRepository):
    def __init__(self):
        self.rows: list[tuple[str, str, float]] = []

    def save(self, name: str, position: str, salary: float) -> None:
        self.rows.append((name, position, salary))


class PayslipFormatter(ABC):
    @abstractmethod
    def format(self, name: str, position: str, salary: float) -> str: ...


class TextPayslipFormatter(PayslipFormatter):
    def format(self, name: str, position: str, salary: float) -> str:
        return f"Розрахунковий лист: {name} ({position}) — {salary:.2f}"


if __name__ == "__main__":
    print(TextPayslipFormatter().format("Анна", "developer", 1234.5))
