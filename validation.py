"""For input validation in select_product, restock_product"""


def to_whole_number(text):
    """Return text as int"""
    try:
        return int(text)
    except ValueError:
        return None