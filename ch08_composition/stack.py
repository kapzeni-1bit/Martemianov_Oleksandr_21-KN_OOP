"""Задача 8.6: Stack делегує списку (не успадковує)."""


class Stack:
    """Стек. Зв'язок: КОМПОЗИЦІЯ + делегування — список створюється
    всередині й прихований; append/insert/sort недоступні."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    s = Stack()
    s.push(1)
    s.push(2)
    print(s.peek(), s.pop(), s.size())
