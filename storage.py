"""Loading and saving of the products and sales as JSON files."""

import json
import os
from pathlib import Path

# The files lie next to this program, no matter where it is started from.
BASE_DIR = Path(__file__).parent
PRODUCTS_FILE = BASE_DIR / "products.json"
SALES_FILE = BASE_DIR / "sales.json"


def default_data():
    """Return five sample products (US-06)."""
    return {
        "next_number": 6,
        "products": [
            {"number": 1, "name": "Coffee beans", "price": 12.50, "stock": 10},
            {"number": 2, "name": "Tea", "price": 6.90, "stock": 25},
            {"number": 3, "name": "Mug", "price": 9.90, "stock": 15},
            {"number": 4, "name": "Chocolate", "price": 3.50, "stock": 40},
            {"number": 5, "name": "Honey", "price": 8.00, "stock": 0}, # 0 for "Out of Stock" testing
        ],
    }


def keep_damaged_file(filename):
    """Rename a damaged file to .bak, so it is not overwritten."""
    backup = str(filename) + ".bak"
    print(f"{filename} is damaged and could not be read.")
    try:
        os.replace(filename, backup)
        print(f"The damaged file was kept as {backup}.")
    except OSError:
        print("The damaged file could not be kept as backup.")
    print("The program starts with default data instead.")


def read_file(filename, expected_type):
    """Return the content of the JSON file, or None if it is missing or damaged.
    
    expected_type is dict or list. Any other content counts as damaged.
    """
    if not os.path.exists(filename):
        return None
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = json.load(file)
    except json.JSONDecodeError:
        keep_damaged_file(filename)
        return None
    except OSError:
        print(f"{filename} could not be opened.")
        return None
    if not isinstance(content, expected_type):
        keep_damaged_file(filename)
        return None
    return content


def write_file(filename, content):
    """Write a list or dictionary to the JSON file; return True if it worked.

    The content is written to a temporary file first. So an abort
    while writing never leaves a half-written file behind.
    """
    temp_name = str(filename) + ".tmp"
    try:
        with open(temp_name, "w", encoding="utf-8") as file:
            json.dump(content, file, indent=2, ensure_ascii=False)
        os.replace(temp_name, filename)
    except OSError:
        print(f"{filename} could not be saved.")
        return False
    return True


def save_products(data):
    """Save all products (US-06)."""
    write_file(PRODUCTS_FILE, data)


def load_products():
    """Load the products, start with the sample if there is no usable file."""
    data = read_file(PRODUCTS_FILE, dict)
    if data is not None and ("products" not in data or "next_number" not in data):
        keep_damaged_file(PRODUCTS_FILE)
        data = None
    if data is None:
        data = default_data()
        save_products(data)
    return data


def load_sales():
    """Load all completed orders; start with an empty list."""
    sales = read_file(SALES_FILE, list)
    if sales is None:
        sales = []
    return sales


def save_sales(sales):
    """Save all completed orders with their invoice data (US-09)."""
    write_file(SALES_FILE, sales)