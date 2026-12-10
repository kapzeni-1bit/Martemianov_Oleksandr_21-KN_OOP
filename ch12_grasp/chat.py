"""Задача 12.8 — Indirection (GRASP)."""


class ChatUser:
    """Користувач чату; знає лише кімнату, а не інших користувачів."""

    def __init__(self, name):
        """Створює користувача поза кімнатою."""
        self._name = name
        self._room = None
        self._inbox = []

    def name(self):
        """Повертає ім'я."""
        return self._name

    def say(self, text):
        """Надсилає повідомлення через кімнату; поза нею → RuntimeError."""
        if self._room is None:
            raise RuntimeError("user is not in a room")
        self._room.broadcast(self, text)

    def receive(self, sender_name, text):
        """Отримує повідомлення від кімнати."""
        self._inbox.append(f"{sender_name}: {text}")

    def inbox(self):
        """Повертає кортеж отриманих повідомлень."""
        return tuple(self._inbox)

    def _attach(self, room):
        """Службовий: прив'язує до кімнати (викликає лише ChatRoom)."""
        self._room = room

    def _detach(self):
        """Службовий: відв'язує від кімнати."""
        self._room = None


class ChatRoom:
    """Indirection: посередник між користувачами, які не знають
    один про одного — вся комунікація проходить через кімнату."""

    def __init__(self):
        """Створює порожню кімнату."""
        self._users = []

    def join(self, user):
        """Додає користувача (повторно — ValueError)."""
        if user in self._users:
            raise ValueError("already in room")
        self._users.append(user)
        user._attach(self)

    def leave(self, user):
        """Видаляє користувача з кімнати."""
        if user not in self._users:
            raise ValueError("not in room")
        self._users.remove(user)
        user._detach()

    def broadcast(self, sender, text):
        """Розсилає повідомлення всім, крім відправника."""
        for user in self._users:
            if user is not sender:
                user.receive(sender.name(), text)


if __name__ == "__main__":
    room = ChatRoom()
    a, b = ChatUser("Оля"), ChatUser("Іван")
    room.join(a)
    room.join(b)
    a.say("Привіт")
    print(b.inbox())
