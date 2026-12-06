"""For input validation."""


def to_whole_number(text):
    """Return text as int or return None if invalid."""
    try:
        return int(text)
    except ValueError:
        return None


def to_price(text):
    """Return text as price with two decimals."""
    try:
        price = round(float(text), 2)
    except ValueError:
        return None
    if price > 0:
        return price
    return None