"""Manual test for remove_from_cart (US-03)."""
from cart import remove_from_cart

for attempt in range(3):
    # Given: a fresh cart with Coffee beans (no. 1) and Tea (no. 2)
    cart = [
        {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
        {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},
    ]
    remove_from_cart(cart)
    print("Cart:", cart)