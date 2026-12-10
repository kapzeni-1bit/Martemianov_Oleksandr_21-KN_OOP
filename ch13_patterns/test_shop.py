import pytest

from ch13_patterns.shop import Shop
from ch13_patterns.shop_cart import Cart
from ch13_patterns.shop_discounts import (
    DiscountStrategy, FixedDiscount, GiftPackaging, NoDiscount, PercentDiscount,
)
from ch13_patterns.shop_products import Product, ProductFactory


def test_factory_vat():
    assert ProductFactory.create("book", "B", 100).price_with_vat() == 107
    assert ProductFactory.create("electronics", "E", 100).price_with_vat() == 120
    with pytest.raises(ValueError):
        ProductFactory.create("food", "F", 1)
    with pytest.raises(ValueError):
        ProductFactory.create("book", "B", -1)


def test_cart_observer_events():
    cart, events = Cart(), []
    listener = lambda *e: events.append(e)  # noqa: E731
    cart.subscribe(listener)
    cart.add(ProductFactory.create("book", "B", 10), 2)
    cart.remove("B", 1)
    cart.unsubscribe(listener)
    cart.remove("B")
    assert events == [("added", "B", 2), ("removed", "B", 1)]
    assert len(cart) == 0


def test_cart_errors():
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add(ProductFactory.create("book", "B", 10), 0)
    with pytest.raises(KeyError):
        cart.remove("nope")
    cart.add(ProductFactory.create("book", "B", 10), 1)
    with pytest.raises(ValueError):
        cart.remove("B", 5)


def test_discount_strategies_and_packaging():
    assert NoDiscount().apply(100) == 100
    assert PercentDiscount(10).apply(100) == 90
    assert FixedDiscount(150).apply(100) == 0
    assert GiftPackaging(PercentDiscount(10), 3).apply(100) == 93
    with pytest.raises(ValueError):
        PercentDiscount(101)
    with pytest.raises(TypeError):
        GiftPackaging("x")


def test_shop_checkout_and_undo_redo():
    shop = Shop()
    shop.add("book", "Kobzar", 100, 2)       # 214
    shop.add("electronics", "Phone", 500)    # 600
    assert shop.checkout() == 814
    assert shop.checkout(PercentDiscount(10), gift=True) == pytest.approx(
        814 * 0.9 + 2)
    shop.undo()
    assert shop.checkout() == 214
    shop.redo()
    assert shop.checkout() == 814
    shop.remove("Kobzar")
    assert shop.checkout() == 600
    shop.undo()
    assert shop.cart.quantity("Kobzar") == 2


def test_empty_checkout_and_empty_undo():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.checkout()
    with pytest.raises(IndexError):
        shop.undo()


def test_extension_new_product_and_discount():
    class Food(Product):
        VAT = 0.0

    ProductFactory.register("food", Food)

    class Half(DiscountStrategy):
        def apply(self, total):
            return total / 2

    shop = Shop()
    shop.add("food", "Bread", 10, 2)
    assert shop.checkout(Half()) == 10
