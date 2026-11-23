"""The shopping cart and its price calculations (US-02, US-03)."""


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