"""Manual test for show_cart (US-03)."""
from cart import show_cart

# Given: 2 x Coffee beans and 1 x Tea (subtotal 31.90, below 50)
show_cart([
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},
])

# Given: an empty cart
show_cart([])