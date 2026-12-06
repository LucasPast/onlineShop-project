"""Input validation: converts typed text into numbers (None if invalid)."""
import math

def to_whole_number(text):
    """Return text as int or return None if invalid."""
    try:
        return int(text)
    except ValueError:
        return None


def to_price(text):
    """Return text as price with two decimals, or None if it is not valid."""
    try:
        price = round(float(text.replace(",", ".")), 2)
    except ValueError:
        return None
    if math.isfinite(price) and price > 0:
        return price
    return None