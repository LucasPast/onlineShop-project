"""Manual test for show_sales_overview (US-09)."""
from orders import show_sales_overview

# Given: no orders yet
show_sales_overview([])

# Given: two orders, the second one with free shipping
sales = [
    {"invoice_number": 1, "date": "01.12.2026", "subtotal": 25.00, "shipping": 7.90, "total": 32.90},
    {"invoice_number": 2, "date": "02.12.2026", "subtotal": 62.50, "shipping": 0, "total": 62.50},
]
show_sales_overview(sales)