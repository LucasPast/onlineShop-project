"""The shopping cart and its price calculations (US-02, US-03)."""

from formatting import format_currency, format_item_line
from products import select_product, show_products
from storage import load_products
from validation import to_whole_number

SHIPPING_COST = 7.90
FREE_SHIPPING_LIMIT = 50.00


def find_cart_item(cart, number):
    """Return the cart item with this product number, or None."""
    for item in cart:
        if item["number"] == number:
            return item
    return None


def put_in_cart(cart, product, quantity):
    """Put the quantity in the cart; False if the stock is too low."""
    item = find_cart_item(cart, product["number"])
    in_cart = 0
    if item is not None:
        in_cart = item["quantity"]
    if in_cart + quantity > product["stock"]:
        return False
    if item is None:
        # The item keeps the name and the price from this moment, so
        # the cart can still be shown if the product is removed.
        cart.append({
            "number": product["number"],
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity,
        })
    else:
        item["quantity"] += quantity
    return True


def add_to_cart(cart):
    """Let the customer choose a product and a quantity (US-02)."""
    data = load_products()
    show_products(data)
    if len(data["products"]) == 0:
        return
    product = select_product(data)
    if product is None:
        return
    if product["stock"] == 0:
        print("This product is out of stock.")
        return
    quantity = to_whole_number(input("Quantity: "))
    if quantity is None or quantity <= 0:
        print("Quantity must be a whole number greater than 0.")
        return
    if put_in_cart(cart, product, quantity):
        print(f"{quantity} x {product['name']} added to your cart.")
    else:
        print(f"Not enough stock for {product['name']}.")


def remove_from_cart(cart):
    """Ask for a product number and remove it from the cart."""
    number = to_whole_number(input("Product number to remove: "))
    item = find_cart_item(cart, number)
    if item is None:
        print("Invalid selection.")
        return
    cart.remove(item)
    print(f"{item['name']} removed from your cart.")


def calculate_totals(cart):
    """Return subtotal, shipping costs and final total of the cart."""
    subtotal = 0
    for item in cart:
        subtotal += item["price"] * item["quantity"]
    # Rounding avoids tiny float errors before the comparison with 50.
    subtotal = round(subtotal, 2)
    if len(cart) > 0 and subtotal < FREE_SHIPPING_LIMIT:
        shipping = SHIPPING_COST
    else:
        shipping = 0
    total = round(subtotal + shipping, 2)
    return subtotal, shipping, total


def print_totals(subtotal, shipping, total):
    """Print subtotal, shipping costs and final total."""
    print(f"Subtotal: {format_currency(subtotal)}")
    print(f"Shipping: {format_currency(shipping)}")
    print(f"Total:    {format_currency(total)}")


def show_cart(cart):
    """Print all items in the cart and the totals (US-03)."""
    print()
    print("--- YOUR CART ---")
    if len(cart) == 0:
        print("Your cart is empty.")
    for item in cart:
        print(f"{item['number']}. {format_item_line(item)}")
    subtotal, shipping, total = calculate_totals(cart)
    print_totals(subtotal, shipping, total)