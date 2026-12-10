"""Задача 5.9: стеки (звичайний, обмежений, з лічильником)."""


class EmptyStackError(IndexError):
    """Спроба взяти елемент з порожнього стека."""


class StackOverflowError(OverflowError):
    """Переповнення обмеженого стека."""


class Stack:
    """Простий стек (LIFO)."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise EmptyStackError("Стек порожній")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise EmptyStackError("Стек порожній")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


class LimitedStack(Stack):
    """Стек із максимальним розміром."""

    def __init__(self, max_size):
        super().__init__()
        if not isinstance(max_size, int) or isinstance(max_size, bool) or max_size <= 0:
            raise ValueError("max_size має бути додатним цілим")
        self.max_size = max_size

    def push(self, item):
        if len(self) >= self.max_size:
            raise StackOverflowError("Стек переповнений")
        super().push(item)


class CountingStack(Stack):
    """Стек, що рахує кількість викликів push."""

    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        self.push_count += 1
        super().push(item)


if __name__ == "__main__":
    ls = LimitedStack(2)
    ls.push(1)
    ls.push(2)
    try:
        ls.push(3)
    except StackOverflowError as e:
        print("Помилка:", e)
    cs = CountingStack()
    for i in range(5):
        cs.push(i)
    cs.pop()
    print("push викликано:", cs.push_count, "розмір:", len(cs))
