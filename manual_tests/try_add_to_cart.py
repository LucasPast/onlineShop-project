"""Manual test for add_to_cart (US-02)."""
from cart import add_to_cart
from storage import load_products

data = load_products()
cart = []
for attempt in range(7):
    add_to_cart(data, cart)
    print("Cart:", cart)