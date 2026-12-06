import json
import os

PRODUCTS_FILE = "products.json"
SALES_FILE = "sales.json"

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

def read_file(filename):
    """Return the JSON file."""
    if not os.path.exists(filename):
        return None
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print(f"{filename} is damaged and could not be read.")
        print("The Program starts with default data instead.")
        return None


def write_file(filename, content):
    """Write a list or dictionary to the JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(content, file, indent=2, ensure_ascii=False)


def save_products(data):
    """Save all products (US-06)."""
    write_file(PRODUCTS_FILE, data)


def load_products():
    """Load the products, start with the sample if there is no file."""
    data = read_file(PRODUCTS_FILE)
    if data is None:
        data = default_data()
        save_products(data)
    return data


def load_sales():
    """Load all completed orders; start with an empty list."""
    sales = read_file(SALES_FILE)
    if sales is None:
        sales = []
    return sales


def save_sales(sales):
    """Save all completed orders with their invoice data (US-09)."""
    write_file(SALES_FILE, sales)