"""Tests for the cart functions (US-02)."""
from cart import find_cart_item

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

print("All tests passed.")