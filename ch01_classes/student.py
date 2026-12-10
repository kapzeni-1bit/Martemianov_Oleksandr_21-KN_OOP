from typing import Optional


class Student:
    """Студент: прізвище та список оцінок (0..100)."""

    def __init__(self, surname: str) -> None:
        self.surname = surname
        self.grades: list[int] = []

    def add_grade(self, g: int) -> None:
        """Додати оцінку."""
        if not 0 <= g <= 100:
            raise ValueError("Оцінка має бути в межах 0..100")
        self.grades.append(g)

    def average(self) -> float:
        """Середня оцінка (0.0, якщо оцінок немає)."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def best(self) -> Optional[int]:
        """Найкраща оцінка (None, якщо оцінок немає)."""
        return max(self.grades) if self.grades else None

    def has_debt(self) -> bool:
        """Чи є оцінка нижче 60."""
        return any(g < 60 for g in self.grades)


if __name__ == "__main__":
    s1, s2 = Student("Іваненко"), Student("Петренко")
    s1.add_grade(90)
    s1.add_grade(50)
    s2.add_grade(75)
    print(s1.average(), s1.has_debt(), s2.average(), s2.has_debt())
