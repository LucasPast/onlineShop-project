"""Manual tests for cart.py (US-02, US-03)."""
from cart import show_cart, remove_from_cart, add_to_cart

# ---------------------------------------------------------------
print("--- Test: show_cart (US-03) ---")

# Given: 2 x Coffee beans and 1 x Tea (subtotal 31.90, below 50)
show_cart([
    {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},
])

# Given: an empty cart
show_cart([])

# ---------------------------------------------------------------
print()
print("--- Test: remove_from_cart (US-03) ---")
print("Enter: 1, then 99, then abc")

for attempt in range(3):
    # Given: a fresh cart with Coffee beans (no. 1) and Tea (no. 2)
    cart = [
        {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2},
        {"number": 2, "name": "Tea", "price": 6.90, "quantity": 1},
    ]
    # When: the user removes a product
    remove_from_cart(cart)
    # Then: the cart is shown, so we can check the result
    print("Cart:", cart)

# ---------------------------------------------------------------
print()
print("--- Test: add_to_cart (US-02) ---")
print("Try: valid product + quantity, quantity 0, -1, abc, 1000,")
print("     product 99, product 5 (out of stock)")

# Given: an empty cart (add_to_cart loads the products itself)
cart = []
for attempt in range(7):
    # When: the user adds a product
    add_to_cart(cart)
    # Then: the cart is shown after every attempt
    print("Cart:", cart)