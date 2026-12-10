"""Задача 2.6: клас Ticket."""


class Ticket:
    """Квиток з автоматичним унікальним зростаючим id."""

    _counter = 0

    def __init__(self, title=""):
        """Створює квиток; id призначається автоматично (1, 2, 3, ...)."""
        if not isinstance(title, str):
            raise TypeError("title має бути рядком")
        Ticket._counter += 1
        self.id = Ticket._counter
        self.title = title

    @classmethod
    def created(cls):
        """Кількість створених квитків."""
        return cls._counter

    @classmethod
    def reset(cls):
        """Скидає лічильник (корисно для тестів)."""
        cls._counter = 0

    def __repr__(self):
        return f"Ticket(id={self.id}, title={self.title!r})"


if __name__ == "__main__":
    t1 = Ticket("Концерт")
    t2 = Ticket("Кіно")
    t3 = Ticket()
    print(t1, t2, t3)
    print("Створено:", Ticket.created())
