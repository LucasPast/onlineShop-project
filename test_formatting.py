"""Tests for the formatting functions (US-03)."""
from formatting import format_currency, format_item_line

# Two decimals with CHF
assert format_currency(7.9) == "CHF 7.90"

# Given: 2 x Coffee beans at 12.50
item = {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}
# Name padded to 20 characters, line total = price x quantity
expected = "Coffee beans" + " " * 8 + " 2 x CHF 12.50 = CHF 25.00"
assert format_item_line(item) == expected

print("All tests passed.")