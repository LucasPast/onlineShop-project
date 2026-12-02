"""Manual test for open_invoice (US-09)."""
from orders import create_invoice, open_invoice

# Given: two saved orders
cart_a = [{"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}]
cart_b = [{"number": 2, "name": "Tea", "price": 6.90, "quantity": 1}]
sales = [create_invoice(1, cart_a), create_invoice(2, cart_b)]

for attempt in range(4):
    open_invoice(sales)