"""Manual tests for orders.py (US-04, US-09).

The tests write test data to products.json and sales.json.
At the end the original data is restored, also if a test fails.
"""
from orders import (confirm_payment, pay, create_invoice, show_invoice,
                    show_sales_overview, open_invoice)
from storage import load_products, load_sales, save_products, save_sales

# Keep the real data, so it can be restored at the end
original_products = load_products()
original_sales = load_sales()

cart_a = [{"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}]
cart_b = [{"number": 2, "name": "Tea", "price": 6.90, "quantity": 1}]

try:
    # -----------------------------------------------------------
    print("--- Test: confirm_payment (US-04) ---")
    print("Enter: yes, no, YES (also try: maybe, empty input)")
    for attempt in range(3):
        result = confirm_payment()
        print("Result:", result)

    # -----------------------------------------------------------
    print()
    print("--- Test: show_invoice ---")
    # Given: an invoice for 2 x Coffee beans
    show_invoice(create_invoice(1, cart_a))

    # -----------------------------------------------------------
    print()
    print("--- Test: show_sales_overview (US-09) ---")
    # Given: no orders yet
    save_sales([])
    show_sales_overview()

    # Given: two orders, the second one with free shipping
    save_sales([
        {"invoice_number": 1, "date": "01.12.2026", "subtotal": 25.00,
         "shipping": 7.90, "total": 32.90},
        {"invoice_number": 2, "date": "02.12.2026", "subtotal": 62.50,
         "shipping": 0, "total": 62.50},
    ])
    show_sales_overview()

    # -----------------------------------------------------------
    print()
    print("--- Test: open_invoice (US-09) ---")
    print("Enter: 1, 2, 999, abc")
    # Given: two saved orders
    save_sales([create_invoice(1, cart_a), create_invoice(2, cart_b)])
    for attempt in range(4):
        open_invoice()

    # -----------------------------------------------------------
    print()
    print("--- Test: pay (US-04) ---")
    print("A: empty cart, B: answer no, C: answer yes,")
    print("D: answer yes, but more than in stock")
    save_sales([])
    small_cart = [
        {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}
    ]
    big_cart = [
        {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 99}
    ]

    # A: empty cart
    print("Result:", pay([]))
    # B: answer no
    print("Result:", pay(small_cart))
    # C: answer yes
    print("Result:", pay(small_cart))
    # D: answer yes, but more than in stock
    print("Result:", pay(big_cart))

finally:
    # Restore the real data, also if a test stopped with an error
    save_products(original_products)
    save_sales(original_sales)
    print()
    print("Original data restored.")