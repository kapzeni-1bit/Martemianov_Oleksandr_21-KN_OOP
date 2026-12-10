"""Задача 3.8: студент із незмінним id та захищеними оцінками."""


class Student:
    """Студент: id (лише читання), ім'я, оцінки (кортеж)."""

    def __init__(self, student_id, name):
        """Створює студента без оцінок."""
        self._id = student_id
        self._grades = []
        self.name = name

    @property
    def id(self):
        """Незмінний ідентифікатор (лише читання)."""
        return self._id

    @property
    def name(self):
        """Ім'я студента."""
        return self._name

    @name.setter
    def name(self, value):
        """Встановлює ім'я (непорожнє)."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def grades(self):
        """Оцінки як кортеж (змінити ззовні не можна)."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Додає оцінку 0..100."""
        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise ValueError("Оцінка має бути числом")
        if not 0 <= grade <= 100:
            raise ValueError("Оцінка має бути в межах 0..100")
        self._grades.append(grade)


if __name__ == "__main__":
    s = Student(1, "Марія")
    s.add_grade(90)
    s.add_grade(75)
    print(s.id, s.name, s.grades)
    try:
        s.add_grade(150)
    except ValueError as e:
        print("Помилка:", e)
