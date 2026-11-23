"""The shopping cart and its price calculations (US-02, US-03)."""


def find_cart_item(cart, number):
    """Return the cart item with this product number, or None."""
    for item in cart:
        if item["number"] == number:
            return item
    return None