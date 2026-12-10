"""Задача 5.6: Person, Student, Teacher."""


class Person:
    """Особа: прізвище та вік."""

    def __init__(self, surname, age):
        if not isinstance(surname, str) or not surname.strip():
            raise ValueError("Прізвище має бути непорожнім рядком")
        if not isinstance(age, int) or isinstance(age, bool) or not 0 <= age <= 150:
            raise ValueError("Вік має бути цілим числом від 0 до 150")
        self.surname = surname
        self.age = age

    def info(self):
        return f"{self.surname}, {self.age} р."


class Student(Person):
    """Студент із групою."""

    def __init__(self, surname, age, group):
        super().__init__(surname, age)
        if not isinstance(group, str) or not group.strip():
            raise ValueError("Група має бути непорожнім рядком")
        self.group = group

    def info(self):
        return super().info() + f", студент групи {self.group}"


class Teacher(Person):
    """Викладач із кафедрою."""

    def __init__(self, surname, age, department):
        super().__init__(surname, age)
        if not isinstance(department, str) or not department.strip():
            raise ValueError("Кафедра має бути непорожнім рядком")
        self.department = department

    def info(self):
        return super().info() + f", кафедра {self.department}"


def students_only(people):
    """Повертає лише студентів зі списку людей (через isinstance)."""
    return [p for p in people if isinstance(p, Student)]


if __name__ == "__main__":
    people = [Person("Шевченко", 40), Student("Коваль", 19, "КН-11"), Teacher("Мельник", 50, "Інформатики")]
    for p in people:
        print(p.info())
    print([s.surname for s in students_only(people)])
