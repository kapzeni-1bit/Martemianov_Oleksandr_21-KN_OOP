"""Задача 12.2 — Creator (GRASP)."""


class Enrollment:
    """Запис студента на курс (створюється лише курсом)."""

    def __init__(self, student):
        """Запам'ятовує студента."""
        self._student = student

    def student(self):
        """Повертає ім'я студента."""
        return self._student


class Course:
    """Курс. Creator: курс агрегує записи (Enrollment) і має дані для
    їх створення, тому саме він створює `Enrollment` у `enroll()`."""

    def __init__(self, title, capacity):
        """Створює курс з обмеженою місткістю (> 0)."""
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._title = title
        self._capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записує студента; дублікат або переповнення → ValueError."""
        if any(e.student() == student for e in self._enrollments):
            raise ValueError(f"{student} already enrolled")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("course is full")
        self._enrollments.append(Enrollment(student))

    def students(self):
        """Повертає кортеж записаних студентів."""
        return tuple(e.student() for e in self._enrollments)


if __name__ == "__main__":
    c = Course("OOP", 2)
    c.enroll("Оля")
    c.enroll("Іван")
    print(c.students())
