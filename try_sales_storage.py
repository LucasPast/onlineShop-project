"""Manual test for load_sales and save_sales (US-09)."""
import os

from storage import SALES_FILE, load_sales, save_sales

# Given: no sales file yet
if os.path.exists(SALES_FILE):
    os.remove(SALES_FILE)
print("Without file:", load_sales())

# When: one order is saved and loaded again
save_sales([{"invoice_number": 1, "total": 32.90}])
print("After saving:", load_sales())

# Clean up: remove the test file again
os.remove(SALES_FILE)