from storage import save_products
from validation import to_whole_number
from formatting import format_currency


def show_products(data):
    """Print all products / number. name price /(US-01)."""
    print()
    print("--- PRODUCTS ---")
    if len(data["products"]) == 0:
        print("No products available.")
    for product in data["products"]:
        price = format_currency(product["price"])
        line = f"{product["number"]}. {product["name"]} {price}"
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
    # ist gleich wie show_products aber statt price ist es mit stock
    pass

def restock_product(data):
    """Add a delivered quantity to the product stock (US-07)."""
    product = select_product(data)
    if product is None:
        print("Invalid selection.")
        return
    quantity = to_whole_number(input("Delivered quantity: "))
    if quantity is None or quantity <= 0:
        print("Quantity must be a whole number greater than 0.")
        return
    product["stock"] += quantity
    save_products(data)
    print(f"New stock of {product["name"]}: {product["stock"]}")


def check_stock(data, cart):
    """Return a message if an item cannot be delivered."""
    # cart: {Produktnummer: Menge}, z. B. {1: 3, 4: 2}
    for number, quantity in cart.items():
        product = find_product(data, number)
        if product is None:
            return f"Product {number} is no longer available."
        if product["stock"] < quantity:
            return f"Not enough stock for {product["name"]}."
    return None


def reduce_stock(data, cart):
    """Reduce each stock by an ordered quantity (US-08)."""
    # cart: {Produktnummer: Menge}, z. B. {1: 3, 4: 2}
    for number, quantity in cart.items():
        product = find_product(data, number)
        product["stock"] -= quantity
    save_products(data)


def add_product(data):
    #Produkt hinzufügen in die bestehende Produktliste
    #vermutlich braucht man eine seperate def für daten abfragen
    pass


def edit_product(data):
    #Produkte innerhalb der Liste anpassen
    pass


def remove_product(data):
    #bestehendes Produkt von der Liste entfernen
    pass