from typing import Optional


class Stack:
    """Стек цілих чисел (LIFO)."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, x: int) -> None:
        """Покласти елемент на вершину."""
        self._items.append(x)

    def pop(self) -> Optional[int]:
        """Зняти елемент з вершини; None, якщо стек порожній."""
        return self._items.pop() if self._items else None

    def peek(self) -> Optional[int]:
        """Подивитися вершину без видалення; None, якщо порожній."""
        return self._items[-1] if self._items else None

    def size(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Чи порожній стек."""
        return not self._items


if __name__ == "__main__":
    a, b = Stack(), Stack()
    a.push(1)
    a.push(2)
    b.push(10)
    print(a.pop(), a.size(), b.peek(), b.size())
