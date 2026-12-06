"""Manual tests for storage.py (US-09).

The tests change products.json and sales.json.
At the end the original data is restored, also if a test fails.
"""
import os

from storage import SALES_FILE, load_products, load_sales
from storage import save_products, save_sales

# Keep the real data, so it can be restored at the end
original_products = load_products()
original_sales = load_sales()

try:
    print("--- Test: load_sales without a sales file ---")
    # Given: no sales file
    if os.path.exists(SALES_FILE):
        os.remove(SALES_FILE)
    # When: the sales are loaded
    # Then: an empty list is expected
    print("Without file:", load_sales())

    print()
    print("--- Test: save_sales and load_sales ---")
    # Given: one order
    save_sales([{"invoice_number": 1, "total": 32.90}])
    # When: the sales are loaded again
    # Then: the same order is expected
    print("After saving:", load_sales())

    print()
    print("--- Test: save_products and load_products ---")
    # Given: the current products
    # When: they are saved and loaded again
    save_products(original_products)
    # Then: nothing has changed
    print("Products unchanged:", load_products() == original_products)

finally:
    # Restore the real data, also if a test stopped with an error
    save_products(original_products)
    save_sales(original_sales)
    print()
    print("Original data restored.")