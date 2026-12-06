# onlineShop-project

A console-based online shop written in Python.
Customers browse products, fill a shopping cart, pay and receive an invoice.
The owner manages products and stock and keeps an overview of all sales. All data is stored in JSON files.

## 📝 Analysis

**Problem**
A small shop wants to sell its products online, but it has no system to show the product range,
to calculate prices and shipping costs correctly, to keep the stock up to date and to keep records of all sales.
Done by hand, this leads to wrong stock levels, wrong totals and missing invoices.

**Scenario**
The program simulates a small online shop.
A customer selects products, puts them in the cart, sees the total price including shipping and confirms the payment.
The program then reduces the stock, shows an invoice and saves the order. 
The owner uses the same program to add, change and remove products, to restock goods and to check all completed orders.
Everything runs in the console, and all data is kept after a restart.


### 👤 User Roles

| Role | Description |
|------|-------------|
| **Customer** | Orders the products, checks what's in his shopping cart, and receives a receipt for the amount paid. |
| **Owner** | Runs the Shop, maintains the Productlist, and keeps records of all sales. |

## 📖 User Stories

### US-01: View products

**As a** customer, **I want** to see all products with their number, name, price and availability, so that I can decide what I want to buy.

#### Acceptance criteria

- When the program starts, the main menu offers "Customer", "Owner" and "Exit". "Exit" ends the program. The customer menu offers "Show products", "Add to cart", "View cart", "Pay" and "Back".
- When the customer chooses "Show products" in the customer menu, all products are displayed, each on its own line in the format `<No>. <Name> CHF <Price>`, e.g., `1. Coffee beans CHF 12.50`. Prices are shown in CHF with exactly two decimal places and already include 8.1% VAT.
- Each product is shown with the same number as in the owner's product list (US-06). The customer uses this number to select a product (US-02).
- Products with a stock of 0 are marked with "OUT OF STOCK" at the end of the line and cannot be added to the cart (US-02).
- Changes made by the owner (new product, changed price, removed product; US-06) are shown immediately. A removed product is no longer shown.
- If there are no products, the message "No products available." is shown.
- Viewing the products does not change the cart or the stock.
- After the list is shown, the customer is back in the customer menu and can add a product to the cart (US-02). "Add to cart" shows the product list again before asking for the product number.

### US-02: Select product and add it to the cart

**As a** customer, **I want** to select a product, specify a quantity and add it to my cart, so that I can prepare my order.

#### Acceptance criteria

- In the customer menu, the customer can choose "Add to cart". The product list is shown, then the customer selects a product with available stock by its number (US-01) and enters a quantity.
- If there are no products, the message "No products available." is shown and nothing else is asked.
- If the product number does not exist or is not a number (e.g., 99, abc), the message "Invalid selection." is shown. If the product is out of stock, the message "This product is out of stock." is shown. In both cases the cart remains unchanged.
- The quantity must be a positive integer. Any other quantity input (e.g., 0, -3, abc) is rejected with the message "Quantity must be a whole number greater than 0.", and the cart remains unchanged.
- If adding the requested quantity would make the total quantity of a product in the cart exceed its available stock, the message "Not enough stock for `<Name>`." is shown and the cart remains unchanged.
- If the product and quantity are valid, the requested quantity is added to the cart and the message `<Quantity> x <Name> added to your cart.` is shown. If the product is already in the cart, its quantity is increased rather than creating a duplicate entry.
- The cart item keeps the name and the price from the moment it was added, so the cart can still be shown if the owner removes the product later.
- The cart is kept when the customer chooses "Back" and returns to the main menu. After that, the customer can continue selecting and adding further products.
---

### US-03: View cart and total price

**As a** customer, **I want** to view and edit the contents of my shopping cart and see the total price, including shipping costs, so that I can review my order before paying.

#### Acceptance criteria

- When the customer chooses "View cart", all products in the cart are displayed with their names, quantities, unit prices and line totals, each line starting with the product number. Each line total is calculated as the unit price multiplied by the quantity. Product names longer than 20 characters are shortened with `...`, so the columns stay aligned.
- The subtotal is calculated as the sum of all line totals. The final total is calculated as the subtotal plus any applicable shipping costs.
- All product prices already include 8.1% VAT. VAT is not added again when calculating the subtotal or final total.
- If the cart is not empty and the subtotal is below CHF 50.00, shipping costs CHF 7.90, including VAT. Shipping is free if the subtotal is CHF 50.00 or more.
- If the cart is empty, the message "Your cart is empty." is shown and the subtotal, shipping costs and final total are all CHF 0.00. The cart menu then closes automatically.
- All monetary amounts are displayed in CHF with exactly two decimal places.
- Below the cart, the cart options "Remove a product", "Empty cart" and "Back" are offered. To remove a product, the customer enters its product number; an unknown number or a non-number shows "Invalid selection." and the cart stays unchanged. The cart and the totals are updated immediately.
- Viewing the cart does not change its contents or the available stock.

---

### US-04: Pay for order

**As a** customer, **I want** to confirm payment for the items in my cart, so that I can complete my order.

#### Acceptance criteria

- The customer can initiate payment ("Pay" in the customer menu) only if the cart contains at least one product. If the cart is empty, the message "Your cart is empty." is shown and payment cannot proceed.
- Before payment is confirmed, the subtotal, applicable shipping costs and final total are displayed according to the pricing rules defined in US-03.
- The customer is asked "Confirm payment? (yes/no)". The answer is not case-sensitive (`YES` works too). Any other answer shows "Please answer yes or no." and the question is asked again. For this project, payment is considered successful when the customer confirms it.
- If the customer cancels payment, the message "Payment cancelled." is shown, the order is not completed, the cart remains unchanged and no stock is reduced.
- After the customer confirms payment, the available stock is checked again for every product in the cart, using the current data from `products.json`.
- If any product has insufficient stock or was removed by the owner in the meantime (US-06), the entire order is rejected, the message "Not enough stock for `<Name>`." or "`<Name>` is no longer available." is shown, the cart remains unchanged and no stock is reduced.
- If payment is confirmed and sufficient stock is available for every product, the order is completed successfully. The stock is reduced by the purchased quantities (US-08), the invoice is displayed (US-05), the order is saved (US-09) and the cart is then emptied.

---

### US-05: Receive invoice

**As a** customer, **I want** to receive an invoice after my payment, so that I have proof of what I bought and paid.

#### Acceptance criteria

- The invoice is displayed automatically right after a successful payment (US-04).
- If the payment is cancelled or rejected because of insufficient stock (US-04, US-08), no invoice is displayed.
- The invoice shows a unique invoice number with four digits (e.g., `Invoice No. 0001`) and the date and time of the purchase in the format `DD.MM.YYYY HH:MM`. The first invoice gets the number 0001, each further invoice the next higher number, also after a program restart.
- Each purchased product is shown on its own line with name, quantity, unit price and line total. The line total is calculated as unit price multiplied by quantity. Names longer than 20 characters are shortened with `...`.
- The invoice shows the subtotal, the shipping costs and the final total according to the pricing rules in US-03 (shipping CHF 7.90 if the subtotal is below CHF 50.00, otherwise CHF 0.00).
- The invoice shows the included VAT amount (`Included VAT: CHF ...`), calculated as `final total x 8.1 / 108.1` and rounded to two decimal places.
- All amounts are shown in CHF with exactly two decimal places.
- Given the cart contains 2 x Product A at CHF 12.50 and 1 x Product B at CHF 20.00, when the payment is successful, then the invoice shows the line totals CHF 25.00 and CHF 20.00, the subtotal CHF 45.00, shipping CHF 7.90 and the final total CHF 52.90.
- The invoice always shows the prices at the time of purchase. Later price changes or removed products (US-06) do not change it.
- After the invoice is shown, the customer returns to the main menu by pressing Enter. The cart is then empty.

---

### US-06: Manage products

**As an** owner, **I want** to add, edit and remove products, **so that** the product range is always up to date.

#### Acceptance criteria

- In the owner menu, the owner can choose `Manage products`. The current product list is shown above the options `Add product`, `Edit product`, `Remove product` and `Back`.
- The owner can add a product by entering a name, a price and an initial stock.
- A new product is added at the end of the product list and gets the next number (highest number used so far + 1, kept in `next_number`). The numbers of existing products never change, and the number of a removed product is not used again. After a product was removed, the numbering therefore has a gap (e.g., 1–5, 7).
- The name must not be empty; the price must be a number greater than `0`; the initial stock must be a whole number of `0` or more.
  Otherwise, the message `Name must not be empty.`, `Price must be a number greater than 0.` or `Stock must be a number 0 or greater.`
  is shown and nothing is changed. The price may be entered with a decimal point or a decimal comma (`12.5` or `12,50`) and is rounded to two decimal places.
- The owner can change the name, price and stock of an existing product by selecting its number. The current values are shown first. The same input rules as for adding apply.
- The owner can remove an existing product by selecting its number; it is no longer shown in the customer view.
- If the selected product number does not exist or is not a number (e.g., `abc`), the message `Invalid selection.` is shown and nothing is changed.
- Orders that were already completed (invoices, sales record) are not changed when a product is removed or its price is changed.
- Products and stock levels are saved to `products.json` after every change and loaded when they are needed.
  If no usable file exists yet, the program starts with five predefined sample products (one of them with stock 0 to test "OUT OF STOCK").

---

### US-07: Manage stock levels

**As an** owner, **I want** to see the current stock of all products and adjust it when new goods arrive, **so that** I know what is running low and customers can order products again.

#### Acceptance criteria

- In the owner menu, the owner can choose `Stock levels`. The stock list shows every product on its own line in the format `<No>. <Name> <Stock>`.
  If there are no products, the message `No products available.` is shown.
- Products with a stock of `0` are marked with `OUT OF STOCK` at the end of the line.
- The owner can restock a product by selecting its number and entering the delivered quantity. The quantity is added to the current stock and the new stock is shown (`New stock of <Name>: <Stock>`).
- Given the owner enters the quantity `0`, `-3` or `abc`, when a product is restocked, then the message
  `Quantity must be a whole number greater than 0.` is shown and the stock stays unchanged.
- Given the owner selects a product number that does not exist, when a product is restocked, then the message `Invalid selection.`
  is shown and no stock is changed.
- Given a product has a stock of `0`, when the owner restocks it with `5`,
  then the marking `OUT OF STOCK` disappears and customers can order it again.
  
---

### US-08: Reduce stock automatically

**As an** owner, **I want** the stock to be reduced automatically with every completed order, **so that** the inventory is always correct without manual work.

#### Acceptance criteria

- Given the cart contains `3 x Product X` and the stock of `Product X` is `10`, when the payment is successful (US-04),
  then the stock of Product X is `7`.
- If the cart contains several products, the stock of each product is reduced by its own ordered quantity.
- The stock is reduced exactly once per order, only after the payment was successful.
- Given the customer cancels the payment, when they return to the menu, then the stock of all products is unchanged and the cart is kept.
- Given the stock of a product is lower than the ordered quantity (e.g., stock `2`, ordered `3`), when the customer confirms the payment,
  then the message `Not enough stock for <Name>.` is shown, the order is not completed and no stock is changed.
- After a successful order, the new stock is saved to `products.json` (US-06) and is shown immediately in the owner's stock list.

---

### US-09: Sales overview

**As an** owner, **I want** to see all completed orders with their totals in the console, so that I have a clear overview of all sales.

#### Acceptance criteria

- In the owner menu, the owner can choose "Sales overview". Below the overview, the options "Open an invoice", "Export as CSV" and "Back" are offered.
- All completed orders are listed in ascending order of invoice number, each on its own line in the format `<Invoice No.> <Date> CHF <Total>`, e.g., `0001 11.10.2026 CHF 52.90`.
- The total of each order is its final total from the invoice (US-05), including shipping costs, in CHF with exactly two decimal places.
- Below the list, the number of orders and the total revenue are shown, e.g., `Number of orders: 3` and `Total revenue: CHF 146.30`. The total revenue is the sum of the final totals of all orders.
- If no orders exist yet, the message "No orders yet." is shown and the total revenue is CHF 0.00.
- Cancelled or rejected payments (US-04, US-08) do not appear in the overview and are not counted in the total revenue.
- The owner can open a single invoice by entering its invoice number. The invoice is shown exactly as it was displayed to the customer (US-05). If the number does not exist or the input is invalid (e.g., `abc`), the message "Invalid selection." is shown.
- The owner can export the overview as a CSV file (`sales_overview.csv`, separated by semicolons) with the header `Invoice;Date;Time;Subtotal;Shipping;Total` and one row per order, e.g., `0001;05.12.2026;16:33;25.00;7.90;32.90`. If there are no orders, the message "No orders to export." is shown and no file is written.
- After each successful payment, the order is saved with all invoice data (products, quantities, prices, shipping, total, date) to `sales.json`. The overview and the invoices therefore stay complete after a program restart and are not changed when a product is removed or its price is changed (US-06).
 
---

## 🧭 Program Flow (Main Decision & Control Flow)

Every menu runs in a loop (`while True`) until "Back" or "Exit" is chosen.
For an invalid input, a message is shown and the same menu is displayed again.
The program does not load data at the start. Each function loads the products or sales when it needs them, so the data is always up to date.

### Main flow

```text
START (main.py)
  └─ MAIN MENU (loop)
      ├─ "Customer" → customer menu
      ├─ "Owner"    → owner menu
      ├─ "Exit"     → "Goodbye!" → end program
      └─ otherwise  → "Invalid choice." → main menu
```

### Customer menu (US-01 to US-05)

```text
CUSTOMER MENU (loop)
 ├─ "Show products" → display products                     (US-01)
 ├─ "Add to cart"   → check products, check number + quantity
 │                    ├─ invalid / out of stock / not enough stock
 │                    │    → message, cart stays unchanged
 │                    └─ valid → add to cart               (US-02)
 ├─ "View cart"     → CART MENU (loop)                     (US-03)
 |                    ├─ show items, subtotal, shipping, total
 |                    ├─ cart empty → "Your cart is empty." → back
 │                    ├─ "Remove a product" → by product number
 │                    ├─ "Empty cart"
 |                    └─ "Back"
 │                    
 ├─ "Pay"           → see payment flow                     (US-04)
 |                    └─ order completed → back to MAIN MENU
 ├─ "Back"          → return to main menu
 └─ otherwise       → "Invalid choice." → customer menu
```

### Payment flow (US-04, US-05, US-08, US-09)

```text
PAY
 ├─ Cart empty?                  → "Your cart is empty." → back to customer menu
 ├─ Show subtotal, shipping, total
 ├─ Confirm payment? (yes/no, asked until answer valid)
 │    ├─ no                     → "Payment cancelled." → back to customer menu
 │    └─ yes
 ├─ Load products and check stock again for ALL products
 │    ├─ not enough / removed   → error message, nothing changes → back
 │    └─ everything ok
 ├─ 1. Reduce stock and save products.json                  (US-08)
 ├─ 2. Create and show invoice                             (US-05)
 ├─ 3. Save order to sales.json                            (US-09)
 ├─ 4. Empty cart
 └─ Press Enter → back to main menu
```

### Owner menu (US-06 to US-09)

```text
OWNER MENU (loop)
 ├─ "Manage products" → add / edit / remove                (US-06)
 │                      → save products.json after every change
 ├─ "Stock levels"    → show stock, restock a product      (US-07)
 ├─ "Sales overview"  → list, count, revenue               (US-09)
 |                      ├─ "Open an invoice"
 |                      ├─ "Export as CSV"
 |                      └─ "Back"
 ├─ "Back"            → return to main menu
 └─ otherwise         → "Invalid choice." → owner menu
```

### 🌳 Function Tree

```text
main()                                              # main.py
└── main_menu()                                     # menus.py
    ├── customer_menu(cart)
    │   ├── show_products(load_products())          # US-01
    │   ├── add_to_cart(cart)                       # US-02
    │   │   ├── select_product()
    │   │   └── put_in_cart()
    │   ├── cart_menu(cart)                         # US-03
    │   │   ├── show_cart()
    │   │   │   └── calculate_totals() / print_totals() # subtotal, shipping, total
    │   │   └── remove_from_cart()
    │   └── pay(cart)                                   # US-04
    │       ├── confirm_payment()
    │       ├── check_stock()
    │       └── complete_order()
    │           ├── reduce_stock() / save_products()    # US-08
    │           ├── create_invoice() / show_invoice()   # US-05
    │           └── save_sales()                        # US-09
    └── owner_menu()
        ├── products_menu()                             # US-06
        │   └── add_product() / edit_product() / remove_product()
        ├── stock_menu()                                # US-07
        │   └── show_stock() / restock_product()
        └── sales_menu()                                # US-09
            └── show_sales_overview() / open_invoice() / export_sales_csv()
```

## ✅ Project Requirements

### 1. Interactive App (Console Input)

The application interacts with the customer via the console. Customers can:
- View the products
- Select products and quantity
- See the running total in the shopping cart
- Pay for the products in the shopping cart
- Receive an invoice after payment

The application interacts with the owner via the console. Owner can:
- Add, edit and remove products
- Change the quantity
- See the current stock level
- See an overview of all orders, open single invoices and export the overview as CSV

---

### 2. Data Validation

The application validates all user input to ensure data integrity and a smooth user experience. Every menu runs in a loop: after an invalid input, a message is shown and the same menu is displayed again. Nothing is changed when an input is rejected.

| Input | Rule | Message when invalid |
|-------|------|----------------------|
| Menu choice | must be one of the numbered options | `Invalid choice.` |
| Product number | whole number of an existing product | `Invalid selection.` |
| Quantity (cart, restock) | whole number greater than 0 | `Quantity must be a whole number greater than 0.` |
| Product name | must not be empty | `Name must not be empty.` |
| Price | number greater than 0 (`.` or `,`), rounded to 2 decimals; `nan` and `inf` are rejected | `Price must be a number greater than 0.` |
| Stock | whole number of 0 or more | `Stock must be a number 0 or greater.` |
| Payment confirmation | `yes` or `no` (not case-sensitive) | `Please answer yes or no.` (asked again) |

The conversion of typed text into numbers is done in `validation.py` (`to_whole_number`, `to_price`).
Both return `None` for an invalid input, so a wrong entry never crashes the program.

These checks prevent crashes and guide the user to provide correct input, matching the validation requirements described in the project guidelines.

### Decision Rules (short)

| Situation | Decision | Result |
|-----------|--------------|----------|
| Invalid menu entry | Menu loop | Message: same menu again |
| Unknown product number / no number | Validation | “Invalid selection.” |
| Product in stock: 0 | Validation | “This product is out of stock.” |
| Quantity not a whole number > 0 | Validation | “Quantity must be a whole number greater than 0.” |
| Quantity in cart > Stock | Validation | “Not enough stock for <Name>.” |
| Subtotal < CHF 50.00 | Shipping | CHF 7.90 |
| Subtotal ≥ CHF 50.00 | Shipping | CHF 0.00 |
| Cart empty when clicking “View Cart” / ‘Pay’ | Validation | “Your cart is empty.” |
| Payment canceled | Cancellation | “Payment cancelled.”, no changes |
| Insufficient stock at checkout | Cancellation | “Not enough stock for <Name>.” / “<Name> is no longer available.” |
| Unknown invoice number | Validation | “Invalid selection.” |
| CSV export without orders | Validation | “No orders to export.” |

---

### 3. File Processing

The application reads and writes data using JSON files. All files are located next to the program, no matter from which folder it is started.

**Input/output file: `products.json`**: Contains all products with number, name, price and stock, plus the counter `next_number`, which holds the number the next new product will get. It is saved after every change by the owner and after every completed order (new stock).
 
```json
{
  "next_number": 6,
  "products": [
    {"number": 1, "name": "Coffee beans", "price": 12.5, "stock": 10}
  ]
}
```
**Input/output file: `sales.json`**: Contains the list of all completed orders. Each order holds the invoice number, date, time, the purchased items (name, price and quantity at the time of purchase), subtotal, shipping, total and the included VAT.
 
**Output file: `sales_overview.csv`**: Created on request by the owner ("Export as CSV"). One row per order, separated by semicolons, so it can be opened in Excel.
 
**Safe file handling**
 
- If `products.json` is missing, the program starts with five sample products and creates the file.
  If `sales.json` is missing, the program starts with an empty list.
- If a file is damaged (invalid JSON or wrong structure), it is not overwritten.
  It is renamed to `.bak` (e.g., `sales.json.bak`) and the program starts with default data.
- Files are written to a temporary file (`.tmp`) first and then renamed.
  So an abort while writing never leaves a half-written file.
- If a file cannot be opened or saved, an error message is shown instead of a crash.

## ⚙️ Implementation

### Technology
- Python 3.x
- Environment: GitHub Codespaces
- No external libraries

### 🗂️ Repository Structure

```text
Onlineshop/
├── main.py              # starts the program (calls main_menu)
├── menus.py             # all menus: main, customer, cart, owner, products, stock, sales
├── products.py          # show, manage products and stock (US-01, 06, 07, 08)
├── cart.py              # cart and price calculation (US-02, 03)
├── orders.py            # payment, invoice, sales overview, CSV export (US-04, 05, 09)
├── storage.py           # read/write files (products.json, sales.json)
├── validation.py        # converts typed text into numbers (None if invalid)
├── formatting.py        # CHF amounts, invoice lines, invoice numbers
├── tests/               # automated tests (assert)
│   ├── test_cart.py
│   ├── test_formatting.py
│   ├── test_products.py
│   ├── test_orders.py
│   └── test_storage.py
├── manual_tests/        # manual tests (input by hand)
│   ├── try_cart.py
│   ├── try_menus.py
│   ├── try_orders.py
│   └── try_storage.py
├── products.json        # products and stock levels (created automatically)
├── sales.json           # completed orders (created automatically)
├── sales_overview.csv   # CSV export (created on request)
└── README.md
```

### How to Run

1. Open the repository in **GitHub Codespaces**
2. Open the **Terminal**
3. Run:
	```bash
	python3 main.py
	```

### Libraries Used

- `json`: Reads and writes `products.json` and `sales.json`.
- `os`: Checks whether the data files already exist (`os.path.exists`) and replaces files safely (`os.replace`).
- `pathlib`: Finds the folder of the program (`Path(__file__).parent`), so the files are always found.
- `datetime`: Creates the date and time shown on the invoice (DD.MM.YYYY HH:MM).
- `math`: Rejects invalid prices such as `nan` or `inf` (`math.isfinite`).

These libraries are part of the Python standard library, so no external installation is required.

## 👥 Team & Contributions

| Name       | Contribution                                 |
|------------|----------------------------------------------|
| Lucas Pasteur  | US-01, US-05, US-06, US-07, US-08 |
| Sahel Faizi  | US-02, US-03, US-04, US-09 |
