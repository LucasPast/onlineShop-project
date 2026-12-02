from cart import add_to_cart, remove_from_cart, show_cart
from orders import open_invoice, pay, show_sales_overview
from storage import load_products, load_sales, default_data
from products import restock_product, show_products, show_stock
from products import add_product, edit_product, remove_product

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


def customer_menu(data, sales, cart):
    """Run the customer menu until "Back" or a completed payment."""
    options = ["Show products", "Add to cart", "View cart", "Pay", "Back"]
    while True:
        choice = show_menu("CUSTOMER MENU", options)
        if choice == "1":
            show_products(data)
        elif choice == "2":
            add_to_cart(data, cart)
        elif choice == "3":
            cart_menu(cart)
        elif choice == "4":
            # After the invoice the customer is back in the main menu.
            if pay(data, sales, cart):
                return
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def products_menu(data):
    """Add, edit and remove products (US-06)."""
    options = ["Add product", "Edit product", "Remove product", "Back"]
    while True:
        show_products(data)
        choice = show_menu("MANAGE PRODUCTS", options)
        if choice == "1":
            add_product(data)
        elif choice == "2":
            edit_product(data)
        elif choice == "3":
            remove_product(data)
        elif choice == "4":
            return
        else:
            print("Invalid choice.")


def stock_menu(data):
    """Show the stock list; the owner can restock products (US-07)."""
    options = ["Restock a product", "Back"]
    while True:
        show_stock(data)
        if len(data["products"]) == 0:
            return
        choice = show_menu("STOCK OPTIONS", options)
        if choice == "1":
            restock_product(data)
        elif choice == "2":
            return
        else:
            print ("Invalid choice.")


def sales_menu(sales):
    """Show the sales overview; the owner can open invoices (US-09)."""
    options = ["Open an invoice", "Back"]
    while True:
        show_sales_overview(sales)
        if len(sales) == 0:
            return
        choice = show_menu("SALES OPTIONS", options)
        if choice == "1":
            open_invoice(sales)
        elif choice == "2":
            return
        else:
            print("Invalid choice.")
            

def owner_menu(data, sales):
    """Run the owner menu until the owner chooses Back."""
    options = ["Manage products", "Stock levels", "Sales overview", "Back"]
    while True:
        choice = show_menu("OWNER MENU", options)
        if choice == "1":
            products_menu(data)
        elif choice == "2":
            stock_menu(data)
        elif choice == "3":
            sales_menu(sales)
        elif choice == "4":
            return
        else:
            print("Invalid choice")


def main_menu(data, sales, cart):
    """Run the main menu until the user chooses Exit."""
    options = ["Customer", "Owner", "Exit"]
    while True:
        choice = show_menu("MAIN MENU", options)
        if choice == "1":
            customer_menu(data, sales, cart)
        elif choice == "2":
            owner_menu(data, sales)
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Invalid choice.")


def main():
    """Load the data from the files and start the main menu."""
    data = load_products()
    sales = load_sales()
    cart = []
    main_menu(data, sales, cart)

if __name__ == "__main__":
    main()