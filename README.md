# onlineShop-project

## 📝 Analysis

**Problem**


**Scenario**



### 👤 User Roles

| Role | Description |
|------|-------------|
| **Customer** | Orders the products, checks what's in his shopping cart, and receives a receipt for the amount paid. |
| **Owner** | Runs the Shop, maintains the Productlist, and keeps records of all sales. |

## 📖 User Stories

#### US-01: View products

**As a** customer, **I want** to see all products with their number, name, price and availability, so that I can decide what I want to buy.

**Acceptance criteria**

- When the program starts, the main menu offers "Customer", "Owner" and "Exit". "Exit" ends the program. The customer menu offers "Show products", "Add to cart", "View cart", "Pay" and "Back".
- When the customer chooses "Show products" in the customer menu, all products are displayed, each on its own line in the format `<No>. <Name> CHF <Price>`, e.g., `1. Coffee beans CHF 12.50`. Prices are shown in CHF with exactly two decimal places and already include 8.1% VAT.
- Each product is shown with the same number as in the owner's product list (US-06). The customer uses this number to select a product (US-02).
- Products with a stock of 0 are marked with "OUT OF STOCK" at the end of the line and cannot be added to the cart (US-02).
- Changes made by the owner (new product, changed price, removed product; US-06) are shown immediately. A removed product is no longer shown.
- If there are no products, the message "No products available." is shown.
- Viewing the products does not change the cart or the stock.
- After the list is shown, the customer can select a product (US-02) or return to the customer menu.

## US-02: Select product and add it to the cart

As a customer,I want to select a product, specify a quantity and add it to my cart, so that I can prepare my order.

### Acceptance criteria

- In the customer menu, the customer can choose "Add to cart", select a product with available stock from the product list by its number (US-01) and enter a quantity.
- If the product number does not exist or is not a number (e.g., 99, abc), the message "Invalid selection." is shown. If the product is out of stock, the message "This product is out of stock." is shown. In both cases the cart remains unchanged.
- The quantity must be a positive integer. Any other quantity input (e.g., 0, -3, abc) is rejected with the message "Quantity must be a whole number greater than 0.", and the cart remains unchanged.
- If adding the requested quantity would make the total quantity of a product in the cart exceed its available stock, the message "Not enough stock for <Name>." is shown and the cart remains unchanged.
- If the product and quantity are valid, the requested quantity is added to the cart. If the product is already in the cart, its quantity is increased rather than creating a duplicate entry.
- After adding a product, the customer can continue selecting and adding further products.

---

## US-03: View cart and total price

As a customer, I want to view and edit the contents of my shopping cart and see the total price, including shipping costs, so that I can review my order before paying.

### Acceptance criteria

- When the customer chooses "View cart", all products in the cart are displayed with their names, quantities, unit prices and line totals. Each line total is calculated as the unit price multiplied by the quantity.
- The subtotal is calculated as the sum of all line totals. The final total is calculated as the subtotal plus any applicable shipping costs.
- All product prices already include 8.1% VAT. VAT is not added again when calculating the subtotal or final total.
- If the cart is not empty and the subtotal is below CHF 50.00, shipping costs CHF 7.90, including VAT. Shipping is free if the subtotal is CHF 50.00 or more.
- If the cart is empty, the message "Your cart is empty." is shown and the subtotal, shipping costs and final total are all CHF 0.00.
- All monetary amounts are displayed in CHF with exactly two decimal places.
- The customer can remove a single product from the cart or empty the whole cart. The cart and the totals are updated immediately.
- Viewing the cart does not change its contents or the available stock.

---

## US-04: Pay for order

As a customer, I want to confirm payment for the items in my cart, so that I can complete my order.

### Acceptance criteria

- The customer can initiate payment ("Pay" in the customer menu) only if the cart contains at least one product. If the cart is empty, the message "Your cart is empty." is shown and payment cannot proceed.
- Before payment is confirmed, the subtotal, applicable shipping costs and final total are displayed according to the pricing rules defined in US-03.
- The customer can confirm or cancel the payment. For this project, payment is considered successful when the customer confirms it.
- If the customer cancels payment, the order is not completed, the cart remains unchanged and no stock is reduced.
- After the customer confirms payment, the available stock is checked again for every product in the cart.
- If any product has insufficient stock or was removed by the owner in the meantime (US-06), the entire order is rejected, the message "Not enough stock for <Name>." or "<Name> is no longer available." is shown, the cart remains unchanged and no stock is reduced.
- If payment is confirmed and sufficient stock is available for every product, the order is completed successfully. The stock is reduced by the purchased quantities (US-08), the invoice is displayed (US-05), the order is saved (US-09) and the cart is then emptied.
#### US-05: Receive invoice

**As a** customer, **I want** to receive an invoice after my payment, so that I have proof of what I bought and paid.

**Acceptance criteria**

- The invoice is displayed automatically right after a successful payment (US-04).
- If the payment is cancelled or rejected because of insufficient stock (US-04, US-08), no invoice is displayed.
- The invoice shows a unique invoice number with four digits (e.g., `Invoice No. 0001`) and the date and time of the purchase in the format `DD.MM.YYYY HH:MM`. The first invoice gets the number 0001, each further invoice the next higher number, also after a program restart.
- Each purchased product is shown on its own line with name, quantity, unit price and line total. The line total is calculated as unit price multiplied by quantity.
- The invoice shows the subtotal, the shipping costs and the final total according to the pricing rules in US-03 (shipping CHF 7.90 if the subtotal is below CHF 50.00, otherwise CHF 0.00).
- The invoice shows the note "All prices include 8.1% VAT." and the included VAT amount, calculated as `final total x 8.1 / 108.1` and rounded to two decimal places.
- All amounts are shown in CHF with exactly two decimal places.
- Given the cart contains 2 x Product A at CHF 12.50 and 1 x Product B at CHF 20.00, when the payment is successful, then the invoice shows the line totals CHF 25.00 and CHF 20.00, the subtotal CHF 45.00, shipping CHF 7.90 and the final total CHF 52.90.
- The invoice always shows the prices at the time of purchase. Later price changes or removed products (US-06) do not change it.
- After the invoice is shown, the customer can return to the main menu by pressing Enter. The cart is then empty.

---

#### US-06: Manage products

**As an** owner, **I want** to add, edit the price of and remove products, **so that** the product range is always up to date.

**Acceptance criteria**

- In the owner menu, the owner can choose `Manage products`. The owner can add a product by entering a name, a price and an initial stock.
- A new product is added at the end of the product list and gets the next number (highest number used so far + 1).
  The numbers of existing products never change, and the number of a removed product is not used again.
- The name must not be empty; the price must be a number greater than `0`; the initial stock must be a whole number of `0` or more.
  Otherwise, the message `Name must not be empty.`, `Price must be a number greater than 0.` or `Stock must be a whole number of 0 or more.`
  is shown and nothing is changed.
- The owner can change the name, price and stock of an existing product by selecting its number. The same input rules as for adding apply.
- The owner can remove an existing product by selecting its number; it is no longer shown in the customer view.
- If the selected product number does not exist or is not a number (e.g., `abc`), the message `Invalid selection.` is shown and nothing is changed.
- Orders that were already completed (invoices, sales record) are not changed when a product is removed or its price is changed.
- Products and stock levels are saved to a file (e.g., `products.json`) after every change and loaded when the program starts.
  If no file exists yet, the program starts with five predefined sample products. 

---

#### US-07: Manage stock levels

**As an** owner, **I want** to see the current stock of all products and adjust it when new goods arrive, **so that** I know what is running low and customers can order products again.

**Acceptance criteria**

- In the owner menu, the owner can choose `Stock levels`. The stock list shows every product on its own line in the format <No>. <Name> <Stock>.
  If there are no products, the message `No products available.` is shown.
- Products with a stock of `0` are marked with `OUT OF STOCK` at the end of the line.
- The owner can restock a product by selecting its number and entering the delivered quantity. The quantity is added to the current stock.
- Given the owner enters the quantity `0`, `-3` or `abc`, when a product is restocked, then the message
  `Quantity must be a whole number greater than 0.` is shown and the stock stays unchanged.
- Given the owner selects a product number that does not exist, when a product is restocked, then the message `Invalid selection.`
  is shown and no stock is changed.
- Given a product has a stock of `0`, when the owner restocks it with `5`,
  then the marking `OUT OF STOCK` disappears and customers can order it again. 
  
---

#### US-08: Reduce stock automatically

**As an** owner, **I want** the stock to be reduced automatically with every completed order, **so that** the inventory is always correct without manual work.

**Acceptance criteria**

- Given the cart contains `3 x Product X` and the stock of `Product X` is `10`, when the payment is successful (US-04),
  then the stock of Product X is `7`.
- If the cart contains several products, the stock of each product is reduced by its own ordered quantity.
- The stock is reduced exactly once per order, only after the payment was successful.
- Given the customer cancels the payment, when they return to the menu, then the stock of all products is unchanged and the cart is kept.
- Given the stock of a product is lower than the ordered quantity (e.g., stock `2`, ordered `3`), when the customer confirms the payment,
  then the message `Not enough stock for <Name>.` is shown, the order is not completed and no stock is changed.
- After a successful order, the new stock is shown immediately in the owner's stock list and saved (US-06). 

---

#### US-09: Sales overview

**As an** owner, **I want** to see all completed orders with their totals in the console, so that I have a clear overview of all sales.

**Acceptance criteria**

- In the owner menu, the owner can choose "Sales overview".
- All completed orders are listed in ascending order of invoice number, each on its own line in the format `<Invoice No.> <Date> CHF <Total>`, e.g., `0001 11.10.2026 CHF 52.90`.
- The total of each order is its final total from the invoice (US-05), including shipping costs, in CHF with exactly two decimal places.
- Below the list, the number of orders and the total revenue are shown, e.g., `Number of orders: 3` and `Total revenue: CHF 146.30`. The total revenue is the sum of the final totals of all orders.
- If no orders exist yet, the message "No orders yet." is shown and the total revenue is CHF 0.00.
- Cancelled or rejected payments (US-04, US-08) do not appear in the overview and are not counted in the total revenue.
- The owner can open a single invoice by entering its invoice number. The invoice is shown exactly as it was displayed to the customer (US-05). If the number does not exist or the input is invalid (e.g., `abc`), the message "Invalid selection." is shown.
- After each successful payment, the order is saved with all invoice data (products, quantities, prices, shipping, total, date) to a file (e.g., `sales.json`). The overview and the invoices therefore stay complete after a program restart and are not changed when a product is removed or its price is changed (US-06).

---

**Use cases:**
- Show Menu (from `menu.txt`)
- Create Order (choose pizzas)
- Show Current Order and Total
- Print Invoice (to `invoice_xxx.txt`)

## 🧭 Program Flow (Main Decision & Control Flow)

Every menu runs in a loop (`while True`) until "Back" or "Exit" is chosen.
For an invalid input, a message is shown and the same menu is displayed again.

### Main flow

```text
START
 └─ Load products and sales from files              (storage.py)
     └─ MAIN MENU (loop)
         ├─ "Customer" → customer menu
         ├─ "Owner"    → owner menu
         ├─ "Exit"     → end program
         └─ otherwise  → "Invalid choice." → main menu
```

### Customer menu (US-01 to US-05)

```text
CUSTOMER MENU (loop)
 ├─ "Show products" → display products                     (US-01)
 ├─ "Add to cart"   → check product number + quantity
 │                    ├─ invalid / out of stock / not enough stock
 │                    │    → message, cart stays unchanged
 │                    └─ valid → add to cart               (US-02)
 ├─ "View cart"     → cart empty?
 │                    ├─ yes → "Your cart is empty."
 │                    └─ no  → items, subtotal, shipping, total (US-03)
 │                             → remove one product or empty the cart
 ├─ "Pay"           → see payment flow                     (US-04)
 ├─ "Back"          → return to main menu
 └─ otherwise       → "Invalid choice." → customer menu
```

### Payment flow (US-04, US-05, US-08, US-09)

```text
PAY
 ├─ Cart empty?                  → "Your cart is empty." → back to customer menu
 ├─ Show subtotal, shipping, total
 ├─ Confirm payment?
 │    ├─ no                     → nothing changes → back to customer menu
 │    └─ yes
 ├─ Check stock again for ALL products
 │    ├─ not enough / removed   → error message, nothing changes → back
 │    └─ everything ok
 ├─ 1. Reduce stock                                        (US-08)
 ├─ 2. Create and show invoice                             (US-05)
 ├─ 3. Save order to sales.json                            (US-09)
 ├─ 4. Empty cart
 └─ Press Enter → back to customer menu
```

### Owner menu (US-06 to US-09)

```text
OWNER MENU (loop)
 ├─ "Manage products" → add / edit / remove                (US-06)
 │                      → save products.json after every change
 ├─ "Stock levels"    → show stock, restock a product      (US-07)
 ├─ "Sales overview"  → list, count, revenue, open invoice (US-09)
 ├─ "Back"            → return to main menu
 └─ otherwise         → "Invalid choice." → owner menu
```

### 🌳 Function Tree

```text
main()
├── load_products() / load_sales()                  # storage.py
└── main_menu()
    ├── customer_menu()
    │   ├── show_products()                         # US-01
    │   ├── add_to_cart()                           # US-02
    │   ├── view_cart()                             # US-03
    │   │   └── calculate_totals()                  # subtotal, shipping, total
    │   └── pay()                                   # US-04
    │       ├── check_stock()
    │       ├── reduce_stock()                      # US-08
    │       ├── create_invoice() / show_invoice()   # US-05
    │       └── save_sale()                         # US-09
    └── owner_menu()
        ├── manage_products()                       # US-06
        ├── show_stock() / restock_product()        # US-07
        └── show_sales_overview()                   # US-09
```

## ✅ Project Requirements

### 1. Interactive App (Console Input)

The application interacts with the customer via the console. Customers can:
- View the products
- Select products and quantity
- See the running total in the shopping cart
- Pay for the products in the shopping cart
- Receive an invoice generated as a file

The application interacts with the owner via the console. Owner can:
- Add and remove products
- Change the quantity
- See the current stock level
- See an overview of all orders

---

### 2. Data Validation

The application validates all user input to ensure data integrity and a smooth user experience. This is implemented in `main-invoice.py` as follows:

- **Menu selection:** When the user enters a pizza number, the program checks if the input is a digit and within the valid menu range:
	```python
	if not choice.isdigit() or not (1 <= int(choice) <= len(menu)):
			print("⚠️ Invalid choice.")
			continue
	```
	This ensures only valid menu items can be ordered.

- **Quantity input:** After a pizza is selected, the program asks for the quantity until a whole number of at least 1 is entered:
	```python
	if not quantity.isdigit() or int(quantity) < 1:
			print("⚠️ Invalid quantity.")
			continue
	```
	This rejects `0`, negative numbers, decimal numbers, and text.

- **Menu file validation:** When reading the menu file, the program checks for valid price values and skips invalid lines:
	```python
	try:
			menu.append({"name": name, "size": size, "price": float(price)})
	except ValueError:
			print(f"⚠️ Skipping invalid line: {line.strip()}")
	```

- **Main menu options:** The main menu checks for valid options and handles invalid choices gracefully:
	```python
	else:
			print("⚠️ Invalid choice.")
	```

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
| Payment canceled | Cancellation | No changes |
| Insufficient stock at checkout | Cancellation | “Not enough stock for <Name>.” / “<Name> is no longer available.” |

---

### 3. File Processing

The application reads and writes data using files:

- **Input file:** `menu.txt` — Contains the pizza menu, one item per line in the format `PizzaName;Size;Price`.
	- Example:
		```
		Margherita;Medium;12.50
		Salami;Large;15.00
		Funghi;Small;9.00
		```
	- The application reads this file at startup to display available pizzas.

- **Output file:** `invoice_001.txt` (and similar) — Generated when an order is completed. Contains a summary of the order, including items, quantities, prices, discounts, and totals.
	- Example:
		```
		🍕 PIZZA RP INVOICE
		---------------------
		3x Diavola (Large) - CHF 52.50
		---------------------
		Discount: 10% discount (-CHF 5.25)
		TOTAL: CHF 47.25
		```
		- The output file serves as a record for both the user and the pizzeria, ensuring accuracy and transparency.

## ⚙️ Implementation

### Technology
- Python 3.x
- Environment: GitHub Codespaces
- No external libraries

### 🗂️ Repository Structure

```text
Onlineshop/
├── main.py          # start, main menu, customer menu, owner menu (control flow)
├── storage.py       # read/write files (products.json, sales.json)
├── products.py      # show, manage products and stock (US-01, 06, 07)
├── cart.py          # cart and price calculation (US-02, 03)
├── orders.py        # payment, invoice, sales overview (US-04, 05, 08, 09)
├── products.json    # products and stock levels (created automatically)
├── sales.json       # completed orders (created automatically)
└── README.md
```

### How to Run
> 🚧 Adjust if needed.
1. Open the repository in **GitHub Codespaces**
2. Open the **Terminal**
3. Run:
	```bash
	python3 main.py
	```

### Libraries Used

- `os`: Used for file and path operations, such as checking if the menu file exists and creating new files.
- `glob`: Used to find all invoice files matching a pattern (e.g., `invoice_*.txt`) to determine the next invoice number.

These libraries are part of the Python standard library, so no external installation is required. They were chosen for their simplicity and effectiveness in handling file management tasks in a console application.


## 👥 Team & Contributions

> 🚧 Fill in the names of all team members and describe their individual contributions below. Each student should be responsible for at least one part of the project.

| Name       | Contribution                                 |
|------------|----------------------------------------------|
| Lucas Pasteur  | tbd  |
| Sahel Faizi  | tbd  |
| Nithushan Shanthanigethan  | tbd  |
