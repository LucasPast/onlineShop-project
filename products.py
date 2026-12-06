"""Product list, stock handling and product management (US-01, US-06, US-07, US-08)."""

from storage import save_products, load_products
from validation import to_whole_number, to_price
from formatting import format_currency


def show_products(data):
    """Print all products with number, name and price /(US-01)."""
    print()
    print("--- PRODUCTS ---")
    if len(data["products"]) == 0:
        print("No products available.")
    for product in data["products"]:
        price = format_currency(product["price"])
        line = f"{product['number']}. {product['name']} {price}"
        if product["stock"] == 0:
            line += " OUT OF STOCK"
        print(line)


def find_product(data, number):
    """Return the product with this number."""
    for product in data["products"]:
        if product["number"] == number:
            return product
    return None


def select_product(data):
    """Ask for product number and return product."""
    number = to_whole_number(input("Product number: "))
    product = find_product(data, number)
    if product is None:
        print("Invalid selection.")
    return product


def show_stock(data):
    """Print all products with number, name and stock (US-07)."""
    print()
    print("--- STOCK LEVELS ---")
    if len(data["products"]) == 0:
        print("No products available.")
    for product in data["products"]:
        line = f"{product['number']}. {product['name']} {product['stock']}"
        if product["stock"] == 0:
            line += " OUT OF STOCK"
        print(line)


def restock_product():
    """Add a delivered quantity to the product stock (US-07)."""
    data = load_products()
    product = select_product(data)
    if product is None:
        return
    quantity = to_whole_number(input("Delivered quantity: "))
    if quantity is None or quantity <= 0:
        print("Quantity must be a whole number greater than 0.")
        return
    product["stock"] += quantity
    save_products(data)
    print(f"New stock of {product['name']}: {product['stock']}")


def read_product_values():
    """Ask for name, price and stock (US-06)."""
    name = input("Name: ").strip()
    if name == "":
        print("Name must not be empty.")
        return None
    price = to_price(input("Price in CHF: "))
    if price is None:
        print("Price must be a number greater than 0.")
        return None
    stock = to_whole_number(input("Stock: "))
    if stock is None or stock < 0:
        print("Stock must be a number 0 or greater.")
        return None
    return name, price, stock


def check_stock(data, cart):
    """Return a message if an item cannot be delivered."""
    for item in cart:
        product = find_product(data, item["number"])
        if product is None:
            return f"{item['name']} is no longer available."
        if product["stock"] < item["quantity"]:
            return f"Not enough stock for {product['name']}."
    return None


def reduce_stock(data, cart):
    """Reduce each stock by an ordered quantity (US-08)."""
    for item in cart:
        product = find_product(data, item["number"])
        product["stock"] -= item["quantity"]


def add_product():
    """Add a new product at the end of the product list (US-06)."""
    data = load_products()
    values = read_product_values()
    if values is None:
        return
    name, price, stock = values
    number = data["next_number"]
    data["products"].append(
        {"number": number, "name": name, "price": price, "stock": stock}
    )
    data["next_number"] += 1
    save_products(data)
    print(f"Product {number} added.")


def edit_product():
    """Change name, price, and stock of an existing product (US-06)."""
    data = load_products()
    product = select_product(data)
    if product is None:
        return
    current_price = format_currency(product["price"])
    print(f"Current: {product['name']}, {current_price}, stock {product['stock']}")
    values = read_product_values()
    if values is None:
        return
    name, price, stock = values
    product["name"] = name
    product["price"] = price
    product["stock"] = stock
    save_products(data)
    print(f"Product {product['number']} updated.")


def remove_product():
    """Remove an existing product from the product list (US-06)."""
    data = load_products()
    product = select_product(data)
    if product is None:
        return
    data["products"].remove(product)
    save_products(data)
    print(f"{product['name']} removed.")