"""Manual test for pay (US-04)."""
from orders import pay
from storage import load_products

data = load_products()
small_cart = [{"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}]
big_cart = [{"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 99}]

# A: empty cart
print("Result:", pay(data, [], []))
# B: answer no
print("Result:", pay(data, [], small_cart))
# C: answer yes
print("Result:", pay(data, [], small_cart))
# D: answer yes, but more than in stock
print("Result:", pay(data, [], big_cart))