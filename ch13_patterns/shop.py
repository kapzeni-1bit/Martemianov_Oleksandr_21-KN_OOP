"""Задача 13.10 — міні-проєкт «Магазин»: фасад над усіма патернами."""

from .shop_cart import Cart
from .shop_discounts import DiscountStrategy, GiftPackaging, PercentDiscount
from .shop_history import AddToCart, RemoveFromCart, ShopHistory
from .shop_products import ProductFactory


class Shop:
    """Поєднує Factory, Observer, Strategy, Decorator та Command."""

    def __init__(self):
        self.cart = Cart()
        self.history = ShopHistory()
        self.log = []
        self.cart.subscribe(lambda *event: self.log.append(event))

    def add(self, kind, name, price, qty=1):
        product = ProductFactory.create(kind, name, price)
        self.history.execute(AddToCart(self.cart, product, qty))

    def remove(self, name, qty=None):
        self.history.execute(RemoveFromCart(self.cart, name, qty))

    def undo(self):
        self.history.undo()

    def redo(self):
        self.history.redo()

    def checkout(self, discount: DiscountStrategy = None, gift=False):
        if len(self.cart) == 0:
            raise ValueError("cart is empty")
        if gift and discount is not None:
            discount = GiftPackaging(discount)
        elif gift:
            from .shop_discounts import NoDiscount
            discount = GiftPackaging(NoDiscount())
        return self.cart.total(discount)


if __name__ == "__main__":
    shop = Shop()
    shop.add("book", "Kobzar", 100, 2)
    shop.add("electronics", "Phone", 500)
    print("total:", shop.checkout(PercentDiscount(10), gift=True))
    shop.undo()
    print("after undo:", shop.checkout())
    print(shop.log)
