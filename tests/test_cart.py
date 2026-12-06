"""Tests for the cart functions (US-02)."""
from cart import find_cart_item, put_in_cart, calculate_totals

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

# Given: 2 x 3.50 and 2 x 12.50 (subtotal 32.00, below 50)
small_cart = [
    {"number": 4, "name": "Chocolate", "price": 3.50, "quantity": 2},
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
]
# Then: shipping 7.90 is added
assert calculate_totals(small_cart) == (32.00, 7.90, 39.90)

# Given: 4 x 12.50 (subtotal exactly 50.00)
limit_cart = [
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 4},
]
# Then: free shipping
assert calculate_totals(limit_cart) == (50.00, 0, 50.00)

# Given: an empty cart, then everything is 0 and there is no shipping
assert calculate_totals([]) == (0, 0, 0)

print("All tests passed.")