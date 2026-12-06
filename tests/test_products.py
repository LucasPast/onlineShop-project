"""
Products Test
Starten:  python test_einfach.py

"""
from products import find_product, check_stock, reduce_stock

# Test Data
data = {
    "products": [
        {"number": 1, "name": "Laptop", "price": 999.0, "stock": 5},
        {"number": 2, "name": "Maus", "price": 25.5, "stock": 0},
    ]
}

# find_product: returns the product with this number
assert find_product(data, 1)["name"] == "Laptop"
assert find_product(data, 99) is None

# check_stock: "None" means "everything is in stock"; otherwise, a message is displayed
cart_ok = [{"number": 1, "name": "Laptop", "quantity": 5}]
cart_too_many = [{"number": 1, "name": "Laptop", "quantity": 6}]
assert check_stock(data, cart_ok) is None
assert check_stock(data, cart_too_many) == "Not enough stock for Laptop."

# reduce_stock: subtracts the ordered quantity from inventory
reduce_stock(data, cart_ok)
assert data["products"][0]["stock"] == 0

print("All tests passed.")