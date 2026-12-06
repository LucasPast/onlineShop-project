"""Tests for the formatting functions (US-03)."""
from formatting import format_currency, format_item_line, short_name

# Two decimals with CHF
assert format_currency(7.9) == "CHF 7.90"

# Given: 2 x Coffee beans at 12.50
item = {"number": 1, "name": "Coffee beans", "price": 12.50, "quantity": 2}
# Then: name padded to 20 characters, numbers right-aligned
expected = "Coffee beans" + " " * 8 + "   2 x  CHF 12.50 =   CHF 25.00"
assert format_item_line(item) == expected

# Given: a name with more than 20 characters
# Then: it is shortened to 20 characters with "..."
assert short_name("Organic Fairtrade Coffee Beans") == "Organic Fairtrade..."
assert short_name("Coffee beans") == "Coffee beans"

# Then: a line with a long name has the same width as a short one
long_item = {"number": 2, "name": "Organic Fairtrade Coffee Beans",
             "price": 21.90, "quantity": 10}
assert len(format_item_line(long_item)) == len(format_item_line(item))

print("All tests passed.")