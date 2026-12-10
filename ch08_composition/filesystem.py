"""Задача 8.9: рекурсивна композиція File / Folder."""


class File:
    """Файл (листок дерева)."""

    def __init__(self, name, size):
        if not isinstance(name, str) or not name:
            raise ValueError("name must be a non-empty string")
        if not isinstance(size, int) or isinstance(size, bool) or size < 0:
            raise ValueError("size must be a non-negative integer")
        self.name = name
        self.size = size

    def total_size(self):
        return self.size

    def count_files(self):
        return 1

    def _find(self, name, prefix):
        path = f"{prefix}/{self.name}"
        return path if self.name == name else None


class Folder:
    """Папка. Зв'язок: КОМПОЗИЦІЯ — папка володіє вмістом (рекурсивно)."""

    def __init__(self, name):
        if not isinstance(name, str) or not name:
            raise ValueError("name must be a non-empty string")
        self.name = name
        self._items = []

    @property
    def items(self):
        return tuple(self._items)

    def add(self, item):
        if not isinstance(item, (File, Folder)):
            raise TypeError("item must be File or Folder")
        if item is self or (isinstance(item, Folder) and item._contains(self)):
            raise ValueError("cycle detected")
        if any(i.name == item.name for i in self._items):
            raise ValueError(f"duplicate name {item.name!r}")
        self._items.append(item)

    def _contains(self, folder):
        return any(i is folder or (isinstance(i, Folder) and i._contains(folder))
                   for i in self._items)

    def total_size(self):
        return sum(i.total_size() for i in self._items)

    def count_files(self):
        return sum(i.count_files() for i in self._items)

    def find(self, name):
        return self._find(name, None)

    def _find(self, name, prefix):
        path = self.name if prefix is None else f"{prefix}/{self.name}"
        for i in self._items:
            r = i._find(name, path)
            if r is not None:
                return r
        return None


if __name__ == "__main__":
    root, d = Folder("root"), Folder("dir")
    root.add(d)
    d.add(File("a.txt", 10))
    root.add(File("b.txt", 5))
    print(root.total_size(), root.count_files(), root.find("a.txt"))
