from storage import save_products


def find_product(data, number):
    for product in data["products"]:
        if product["number"] == number:
            return product
    return None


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
            print("Product no longer available.")
            return False
        if product["stock"] < quantity:
            print(f"Not enough stock for {product['name']}.")
            return False
    return True


def reduce_stock(data, cart):
    # cart: {Produktnummer: Menge}, z. B. {1: 3, 4: 2}
    for number, quantity in cart.items():
        product = find_product(data, number)
        product["stock"] -= quantity
    save_products(data)