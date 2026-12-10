"""Задача 10.1: базові можливості dataclass."""
from dataclasses import dataclass, field, asdict, replace


@dataclass(order=True)
class Point:
    """Точка на площині; порівнюється й сортується за (x, y)."""

    x: float
    y: float


@dataclass
class Student:
    """Студент: ім'я, група та список оцінок."""

    name: str
    group: str = "КН-21"
    grades: list = field(default_factory=list)

    def average(self) -> float:
        """Середня оцінка (0.0, якщо оцінок немає)."""
        return sum(self.grades) / len(self.grades) if self.grades else 0.0


def sort_points(points):
    """Повертає новий відсортований список точок."""
    return sorted(points)


def student_to_dict(student: Student) -> dict:
    """Перетворює студента на словник."""
    return asdict(student)


def student_with(student: Student, **changes) -> Student:
    """Копія студента зі зміненими полями (dataclasses.replace)."""
    return replace(student, **changes)


if __name__ == "__main__":
    print(Point(1, 2) == Point(1, 2))
    print(repr(Point(3, 4)))
    print(sort_points([Point(2, 1), Point(1, 5), Point(1, 2)]))
    s = Student("Олена", grades=[90, 80])
    print(s, student_to_dict(s))
    print(student_with(s, group="КН-22"))
