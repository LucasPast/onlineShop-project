"""Automated tests for orders.py (invoice numbers, invoices, search)."""
from orders import next_invoice_number, create_invoice, find_invoice
from orders import sales_csv_lines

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

# ---------------------------------------------------------------
# sales_csv_lines (US-09)
# Given: no orders
# When: the CSV lines are created
# Then: only the header row is expected
assert sales_csv_lines([]) == ["Invoice;Date;Time;Subtotal;Shipping;Total"]

# Given: one order
order = {"invoice_number": 1, "date": "05.12.2026", "time": "16:33",
         "subtotal": 25.0, "shipping": 7.9, "total": 32.9}
# When: the CSV lines are created
csv_lines = sales_csv_lines([order])
# Then: a header row and one order row with two decimals are expected
assert len(csv_lines) == 2
assert csv_lines[1] == "0001;05.12.2026;16:33;25.00;7.90;32.90"

print("All tests passed.")