"""Manual test for cart_menu (US-03)."""
from main import cart_menu

# Given: a cart with Coffee beans (no. 1) and Tea (no. 2)
cart = [
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},   
]
cart_menu(cart)
print("Cart after the menu:", cart)