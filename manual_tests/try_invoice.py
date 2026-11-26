from orders import next_invoice_number, create_invoice, show_invoice

# 1. next_invoice_number
assert next_invoice_number([]) == 1
assert next_invoice_number([{"invoice_number": 1}]) == 2
assert next_invoice_number([{}, {}, {}]) == 4

# 2. create_invoice
cart = [
    {"number": 1, "name": "Coffee beans", "price": 12.5, "quantity": 2},
    {"number": 2, "name": "Tea", "price": 6.9, "quantity": 1},
]
invoice = create_invoice(1, cart)
assert invoice["invoice_number"] == 1
assert invoice["subtotal"] == 31.9
assert invoice["shipping"] == 7.9
assert invoice["total"] == 39.8
assert len(invoice["date"]) == 10   # DD.MM.YYYY
assert len(invoice["time"]) == 5    # HH:MM
assert len(invoice["items"]) == 2

# Der Warenkorb wird geleert, die Rechnung muss ihre Artikel behalten
cart.clear()
assert len(invoice["items"]) == 2

print("Alle Tests bestanden.")

# 3. show_invoice
show_invoice(invoice)