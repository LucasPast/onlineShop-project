"""Tests for the cart functions (US-02)."""
from cart import find_cart_item, put_in_cart

# Given: a cart with two items, product 4 first, product 1 second
cart = [
    {"number": 4, "name": "Chocolate", "price": 3.50, "quantity": 2},
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 6},
]

# Number in the cart (not the first item)
assert find_cart_item(cart, 1)["name"] == "Coffee beans"
# Number not in the cart
assert find_cart_item(cart, 99) is None
# Empty cart
assert find_cart_item([], 1) is None


# Given: an empty cart and a product with stock 10
coffee = {"number": 1, "name": "Coffee beans", "price": 12.50, "stock": 10}
new_cart = []

# Add 6: new item in the cart
assert put_in_cart(new_cart, coffee, 6) is True
assert new_cart[0]["quantity"] == 6
# Same product again: quantity increased, no second item
assert put_in_cart(new_cart, coffee, 2) is True
assert len(new_cart) == 1
assert new_cart[0]["quantity"] == 8
# 8 + 3 > 10: rejected, cart unchanged
assert put_in_cart(new_cart, coffee, 3) is False
assert new_cart[0]["quantity"] == 8
# 8 + 2 == 10: exactly the stock is allowed
assert put_in_cart(new_cart, coffee, 2) is True
assert new_cart[0]["quantity"] == 10

print("All tests passed.")