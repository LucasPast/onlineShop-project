import json
import os

PRODUCTS_FILE = "products.json"

def default_data():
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


def save_products(data):
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_products():
    if not os.path.exists(PRODUCTS_FILE):
        data = default_data()
        save_products(data)
        return data
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)