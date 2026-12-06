"""All menus of the program: main, customer, owner and their sub-menus."""

from cart import add_to_cart, remove_from_cart, show_cart
from orders import open_invoice, pay, show_sales_overview, export_sales_csv
from products import restock_product, show_products, show_stock
from products import add_product, edit_product, remove_product
from storage import load_products

def show_menu(title, options):
    """Print a numbered menu and return the choice of the user."""
    print()
    print(f"--- {title} ---")
    for index in range(len(options)):
        print(f"{index + 1}. {options[index]}")
    return input("Your choice: ").strip()


def cart_menu(cart):
    """Show the cart; the customer can remove products (US-03)."""
    options = ["Remove a product", "Empty cart", "Back"]
    while True:
        show_cart(cart)
        if len(cart) == 0:
            return
        choice = show_menu("CART OPTIONS", options)
        if choice == "1":
            remove_from_cart(cart)
        elif choice == "2":
            cart.clear()
        elif choice == "3":
            return
        else:
            print("Invalid choice.")


def customer_menu(cart):
    """Run the customer menu until "Back" or a completed payment.

    The cart is created in main_menu, so it is kept after "Back".
    """
    options = ["Show products", "Add to cart", "View cart", "Pay", "Back"]
    while True:
        choice = show_menu("CUSTOMER MENU", options)
        if choice == "1":
            show_products(load_products())
        elif choice == "2":
            add_to_cart(cart)
        elif choice == "3":
            cart_menu(cart)
        elif choice == "4":
            # After the invoice the customer is back in the main menu.
            if pay(cart):
                return
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def products_menu():
    """Add, edit and remove products (US-06)."""
    options = ["Add product", "Edit product", "Remove product", "Back"]
    while True:
        show_products(load_products())
        choice = show_menu("MANAGE PRODUCTS", options)
        if choice == "1":
            add_product()
        elif choice == "2":
            edit_product()
        elif choice == "3":
            remove_product()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")


def stock_menu():
    """Show the stock list; the owner can restock products (US-07)."""
    options = ["Restock a product", "Back"]
    while True:
        show_stock(load_products())
        choice = show_menu("STOCK OPTIONS", options)
        if choice == "1":
            restock_product()
        elif choice == "2":
            return
        else:
            print("Invalid choice.")


def sales_menu():
    """Show the sales overview; the owner can open invoices (US-09)."""
    options = ["Open an invoice", "Export as CSV", "Back"]
    while True:
        show_sales_overview()
        choice = show_menu("SALES OPTIONS", options)
        if choice == "1":
            open_invoice()
        elif choice == "2":
            export_sales_csv()
        elif choice == "3":
            return
        else:
            print("Invalid choice.")
            

def owner_menu():
    """Run the owner menu until the owner chooses Back."""
    options = ["Manage products", "Stock levels", "Sales overview", "Back"]
    while True:
        choice = show_menu("OWNER MENU", options)
        if choice == "1":
            products_menu()
        elif choice == "2":
            stock_menu()
        elif choice == "3":
            sales_menu()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")


def main_menu():
    """Run the main menu until the user chooses Exit."""
    options = ["Customer", "Owner", "Exit"]
    cart = []
    while True:
        choice = show_menu("MAIN MENU", options)
        if choice == "1":
            customer_menu(cart)
        elif choice == "2":
            owner_menu()
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Invalid choice.")