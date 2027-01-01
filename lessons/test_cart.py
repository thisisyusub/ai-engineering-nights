import pytest

from cart import Cart, CartItem


def test_total():
    cart = Cart(limit=10)
    cart.add(CartItem("milk", 1.5, 2))
    cart.add(CartItem("bread", 0.5))
    assert cart.total() == 3.5
    assert cart.names() == ["milk", "bread"]


def test_over_limit():
    cart = Cart(limit=3)
    cart.add(CartItem("milk", 1.5, 2))
    assert not cart.is_over_limit()
    cart.add(CartItem("bread", 0.5))
    assert cart.is_over_limit()


def test_carts_are_separate():
    first = Cart(limit=10)
    second = Cart(limit=10)
    first.add(CartItem("tea", 4.5))
    assert second.names() == []

def test_zero_and_not_over_limit():
    empty_cart = Cart(limit=10)
    assert empty_cart.total() == 0
    assert not empty_cart.is_over_limit()

def test_zero_quantity_raise_error():
    cart = Cart(limit=10)
    with pytest.raises(ValueError):
        cart.add(CartItem("milk", 1.5, quantity=0))


