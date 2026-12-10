"""Задача 3.7: склад із прихованим словником товарів."""


class Inventory:
    """Склад: товар -> кількість. Дані доступні лише через методи."""

    def __init__(self):
        """Створює порожній склад."""
        self._stock = {}

    @staticmethod
    def _check_qty(qty):
        """Кількість має бути додатним цілим."""
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")

    @staticmethod
    def _check_name(name):
        """Назва має бути непорожнім рядком."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва товару не може бути порожньою")

    def add(self, name, qty):
        """Додає qty одиниць товару."""
        self._check_name(name)
        self._check_qty(qty)
        self._stock[name] = self._stock.get(name, 0) + qty

    def remove(self, name, qty):
        """Видаляє qty одиниць; не більше, ніж є на складі."""
        self._check_name(name)
        self._check_qty(qty)
        have = self._stock.get(name, 0)
        if qty > have:
            raise ValueError("Недостатньо товару на складі")
        if qty == have:
            del self._stock[name]
        else:
            self._stock[name] = have - qty

    def quantity(self, name):
        """Кількість товару (0, якщо немає)."""
        return self._stock.get(name, 0)

    def items(self):
        """Повертає копію словника товарів."""
        return dict(self._stock)


if __name__ == "__main__":
    inv = Inventory()
    inv.add("яблука", 10)
    inv.remove("яблука", 3)
    print(inv.quantity("яблука"), inv.items())
    try:
        inv.remove("яблука", 100)
    except ValueError as e:
        print("Помилка:", e)
