"""Automated tests for orders.py (invoice numbers, invoices, search)."""
from orders import next_invoice_number, create_invoice, find_invoice

# ---------------------------------------------------------------
# next_invoice_number
# Given: no sales yet, then the next number is 1
assert next_invoice_number([]) == 1
# Given: one sale with number 1, then the next number is 2
assert next_invoice_number([{"invoice_number": 1}]) == 2
# Given: three sales, then the next number is 4
assert next_invoice_number([{}, {}, {}]) == 4

# ---------------------------------------------------------------
# create_invoice
# Given: 2 x Coffee beans and 1 x Tea
cart = [
    {"number": 1, "name": "Coffee beans", "price": 12.5, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.9, "quantity": 1},
]
# When: invoice number 1 is created
invoice = create_invoice(1, cart)
# Then: number, amounts, date, time and items are correct
assert invoice["invoice_number"] == 1
assert invoice["subtotal"] == 31.9
assert invoice["shipping"] == 7.9
assert invoice["total"] == 39.8
assert len(invoice["date"]) == 10   # DD.MM.YYYY
assert len(invoice["time"]) == 5    # HH:MM
assert len(invoice["items"]) == 2

# Given: the cart is emptied after the payment
cart.clear()
# Then: the invoice still keeps its items
assert len(invoice["items"]) == 2

# ---------------------------------------------------------------
# find_invoice (US-09)
sales = [{"invoice_number": 1}, {"invoice_number": 2}]
# Given: an existing number, then the invoice is found
assert find_invoice(sales, 2)["invoice_number"] == 2
# Given: a number that does not exist, then None is returned
assert find_invoice(sales, 99) is None
# Given: no sales at all, then None is returned
assert find_invoice([], 1) is None

print("All tests passed.")