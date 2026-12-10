"""Задача 10.7: бінарне дерево пошуку."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    """Вузол дерева."""

    value: object
    left: Optional["Node"] = None
    right: Optional["Node"] = None


class BST:
    """Бінарне дерево пошуку (дублікати ігноруються)."""

    def __init__(self, values=()):
        self._root = None
        self._size = 0
        for v in values:
            self.insert(v)

    def insert(self, value) -> None:
        """Вставляє значення."""
        if self._root is None:
            self._root = Node(value)
            self._size = 1
            return
        node = self._root
        while True:
            if value == node.value:
                return
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(value))
                self._size += 1
                return
            node = child

    def __contains__(self, value) -> bool:
        node = self._root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def __len__(self) -> int:
        return self._size

    def height(self) -> int:
        """Висота дерева (порожнє — 0)."""
        def h(node):
            return 0 if node is None else 1 + max(h(node.left), h(node.right))
        return h(self._root)

    def __iter__(self):
        """Обхід зліва-направо (по зростанню) через генератор."""
        def walk(node):
            if node is not None:
                yield from walk(node.left)
                yield node.value
                yield from walk(node.right)
        return walk(self._root)

    def min(self):
        """Найменше значення; ValueError для порожнього дерева."""
        if self._root is None:
            raise ValueError("дерево порожнє")
        node = self._root
        while node.left is not None:
            node = node.left
        return node.value

    def max(self):
        """Найбільше значення; ValueError для порожнього дерева."""
        if self._root is None:
            raise ValueError("дерево порожнє")
        node = self._root
        while node.right is not None:
            node = node.right
        return node.value


if __name__ == "__main__":
    t = BST([5, 3, 8, 1, 4])
    print(list(t), len(t), t.height(), t.min(), t.max(), 4 in t)
