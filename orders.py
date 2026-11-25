"""Payment and the sales overview (US-04, US-09)."""

from cart import calculate_totals, print_totals
from products import check_stock


def confirm_payment():
    """Ask until the answer is yes or no; return True for yes."""
    answer = input("Confirm payment? (yes/no): ").strip().lower()
    while answer != "yes" and answer != "no":
        print("Please answer yes or no.")
        answer = input("Confirm payment? (yes/no): ").strip().lower()
    return answer == "yes"


def pay(data, sales, cart):
    """Handle the payment; return True if the order was completed."""
    if len(cart) == 0:
        print("Your cart is empty.")
        return False
    print()
    print("--- PAYMENT ---")
    subtotal, shipping, total = calculate_totals(cart)
    print_totals(subtotal, shipping, total)
    if not confirm_payment():
        print("Payment cancelled.")
        return False
    # The owner may have changed the stock since the product was put
    # in the cart, so it is checked again for every item (US-04).
    problem = check_stock(data, cart)
    if problem is not None:
        print(problem)
        return False
    return True