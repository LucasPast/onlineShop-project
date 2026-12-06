"""Manual tests for cart_menu in menus.py (US-03)."""
from menus import cart_menu

print("--- Test: cart_menu with two products ---")
print("Try: abc, 99, remove a product, empty cart")
# Given: a cart with Coffee beans (no. 1) and Tea (no. 2)
cart = [
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},
]
# When: the menu is used
cart_menu(cart)
# Then: the cart shows what is left after the menu
print("Cart after the menu:", cart)

print()
print("--- Test: cart_menu with an empty cart ---")
print("Expected: 'Your cart is empty.' and the menu closes")
# Given: an empty cart
cart_menu([])