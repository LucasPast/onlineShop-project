"""Formatting of amounts, invoice lines and invoice numbers."""
NAME_WIDTH = 20


def format_currency(amount):
    """Return an amount with two decimals, e.g. CHF 10.00"""
    return f"CHF {amount:.2f}"


def short_name(name):
    """Return the name, shortened with "..." if it is longer than NAME_WIDTH."""
    if len(name) > NAME_WIDTH:
        return name[:NAME_WIDTH - 3] + "..."
    return name


def format_item_line(item):
    """Return name, quantity, unit price and line total as one line.

    Long names are shortened and the numbers are right-aligned,
    so the columns stay below each other.
    """
    name = short_name(item["name"])
    price = format_currency(item["price"])
    line_total = format_currency(item["price"] * item["quantity"])
    return f"{name:<20} {item['quantity']:>3} x {price:>10} = {line_total:>11}"


def format_invoice_number(number):
    """Return an invoice number with four digits, e.g. 0001."""
    return f"{number:04d}"