"""Payment and the sales overview (US-04, US-09)."""
from datetime import datetime

from cart import calculate_totals, print_totals
from formatting import format_invoice_number, format_item_line, format_currency
from products import check_stock, reduce_stock
from storage import BASE_DIR, load_products, load_sales
from storage import save_products, save_sales
from validation import to_whole_number


VAT_PERCENT = 8.1
LINE = "-" * 51  # same width as an item line on the invoice
SALES_CSV_FILE = BASE_DIR / "sales_overview.csv"


def calculate_vat(total):
    """Return the VAT that is included in a total."""
    return round(total * VAT_PERCENT / (100 + VAT_PERCENT), 2)


def next_invoice_number(sales):
    """Return the number for the next invoice."""
    # Invoices are never deleted, so the numbers continue
    return len(sales) + 1


def create_invoice(number, cart):
    """Return the invoice (a dictionary) for the items in the cart."""
    subtotal, shipping, total = calculate_totals(cart)
    now = datetime.now()
    return {
        "invoice_number": number,
        "date": now.strftime("%d.%m.%Y"),
        "time": now.strftime("%H:%M"),
        # Copy of the cart, so the invoice keeps its items
        # after the cart is emptied.
        "items": cart[:],
        "subtotal": subtotal,
        "shipping": shipping,
        "total": total,
        "vat": calculate_vat(total),
    }


def show_invoice(invoice):
    """Print an invoice. The Owner sees it like a customer (US-05)."""
    print()
    print(LINE)
    print(f"Invoice No. {format_invoice_number(invoice['invoice_number'])}")
    print(f"Date: {invoice['date']} {invoice['time']}")
    print(LINE)
    for item in invoice["items"]:
        print(format_item_line(item))
    print(LINE)
    print_totals(invoice["subtotal"], invoice["shipping"], invoice["total"])
    print(f"Included VAT: {format_currency(invoice['vat'])}")
    print(LINE)


def confirm_payment():
    """Ask until the answer is yes or no; return True for yes."""
    answer = input("Confirm payment? (yes/no): ").strip().lower()
    while answer != "yes" and answer != "no":
        print("Please answer yes or no.")
        answer = input("Confirm payment? (yes/no): ").strip().lower()
    return answer == "yes"


def pay(cart):
    """Handle the payment; return True if the order was completed."""
    if len(cart) == 0:
        print("Your cart is empty.")
        return False
    print()
    print("--- PAYMENT ---")
    subtotal, shipping, total = calculate_totals(cart)
    print_totals(subtotal, shipping, total)
    if not confirm_payment():
        print("Payment cancelled.")
        return False
    data = load_products()
    # The owner may have changed the stock since the product was put
    # in the cart, so it is checked again for every item (US-04).
    problem = check_stock(data, cart)
    if problem is not None:
        print(problem)
        return False
    complete_order(data, cart)
    return True


def complete_order(data, cart):
    """Reduce stock, show and save the invoice, empty the cart."""
    sales = load_sales()
    reduce_stock(data, cart)
    save_products(data)
    invoice = create_invoice(next_invoice_number(sales), cart)
    show_invoice(invoice)
    sales.append(invoice)
    save_sales(sales)
    cart.clear()
    input("Press Enter to continue...")


def show_sales_overview():
    """Print all orders, their number and the total revenue (US-09)."""
    sales = load_sales()
    print()
    print("--- SALES OVERVIEW ---")
    if len(sales) == 0:
        print("No orders yet.")
    revenue = 0
    for invoice in sales:
        number = format_invoice_number(invoice["invoice_number"])
        total = format_currency(invoice["total"])
        print(f"{number} {invoice['date']} {total}")
        revenue += invoice["total"]
    print(f"Number of orders: {len(sales)}")
    print(f"Total revenue: {format_currency(revenue)}")


def sales_csv_lines(sales):
    """Return the sales overview as CSV lines, starting with a header row."""
    lines = ["Invoice;Date;Time;Subtotal;Shipping;Total"]
    for invoice in sales:
        number = format_invoice_number(invoice["invoice_number"])
        lines.append(f"{number};{invoice['date']};{invoice['time']};"
                     f"{invoice['subtotal']:.2f};{invoice['shipping']:.2f};"
                     f"{invoice['total']:.2f}")
    return lines


def export_sales_csv():
    """Save the sales overview as a CSV file (US-09)."""
    sales = load_sales()
    if len(sales) == 0:
        print("No orders to export.")
        return
    try:
        with open(SALES_CSV_FILE, "w", encoding="utf-8") as outfile:
            for line in sales_csv_lines(sales):
                outfile.write(f"{line}\n")
    except OSError:
        print("The CSV file could not be saved.")
        return
    print(f"Sales overview exported to {SALES_CSV_FILE.name}.")


def find_invoice(sales, number):
    """Return the invoice with this number, or None if there is none."""
    for invoice in sales:
        if invoice["invoice_number"] == number:
            return invoice
    return None


def open_invoice():
    """Ask for an invoice number and show this invoice (US-09)."""
    sales = load_sales()
    number = to_whole_number(input("Invoice number: "))
    invoice = find_invoice(sales, number)
    if invoice is None:
        print("Invalid selection.")
        return
    show_invoice(invoice)
    input("Press Enter to continue...")