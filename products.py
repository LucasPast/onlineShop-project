from storage import save_products


def show_products(data):
    """Print all products (US-01)"""
    print()
    print("---PRODUCTS---")
    for product in data["products"]:
        line = f"{product["number"]}. {product["name"]} {product["price"]}"
        if product["stock"] == 0:
            line += " OUT OF STOCK"
        print(line)


def find_product(data, number):
    for product in data["products"]:
        if product["number"] == number:
            return product
    return None


def select_product(data):
    """Ask for product number and return product"""
    number = int(input("Product number: "))
    product = find_product(data, number)
    if product is None:
        print("Invalid selection.")
    return product

def restock_product(data, number, quantity):
    product = find_product(data, number)
    if product is None:
        print("Invalid selection.")
        return
    if quantity <= 0:
        print("Quantity must be a whole number greater than 0.")
        return
    product["stock"] += quantity
    save_products(data)


def check_stock(data, cart):
    # cart: {Produktnummer: Menge}, z. B. {1: 3, 4: 2}
    for number, quantity in cart.items():
        product = find_product(data, number)
        if product is None:
            return f"Product {number} is no longer available."
        if product["stock"] < quantity:
            return f"Not enough stock for {product['name']}."
    return None


def reduce_stock(data, cart):
    # cart: {Produktnummer: Menge}, z. B. {1: 3, 4: 2}
    for number, quantity in cart.items():
        product = find_product(data, number)
        product["stock"] -= quantity
    save_products(data)