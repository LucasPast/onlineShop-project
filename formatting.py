
def format_currency(amount):
    """Return an amount with two decimals, e.g. CHF 10.00"""
    return f"CHF {amount:.2f}"


def format_item_line(item):
    """Return name, quantity, unit price and line total as one line."""
    price = format_currency(item["price"])
    line_total = format_currency(item["price"] * item["quantity"])
    return f"{item['name']:<20} {item['quantity']} x {price} = {line_total}"