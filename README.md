# onlineShop-project

## 📝 Analysis

**Problem**
> 🚧 Describe the real-world problem your application solves. (Not HOW, but WHAT)

💡 Example: In a small local pizzeria, the staff writes orders and calculates totals by hand. This causes mistakes and inconsistent orders or discounts.

**Scenario**
> 🚧 Describe when and how a user will use your application

💡 Example: PizzaRP solves the part of the problem where orders and totals are created by letting a user select items from a menu and automatically generating a correct invoice.

### 👤 User Roles

> 🚧 Identify *who* uses your application before writing stories. Writing every story for a generic "user" hides the fact that different people need different things (M. Cohn, *User Stories Applied*, ch. 3 "User Role Modeling"). Name your roles and use them consistently in your stories.

| Role | Description |
|------|-------------|
| **Customer** | Orders pizzas and wants to know what they have ordered and how much they need to pay. |
| **Staff member** | Takes orders at the counter and enters them into the console application. |
| **Owner** | Runs the pizzeria, maintains the menu, and keeps records of all sales. |

### 📖 User Stories

> 🚧 **How to write a good user story**
>
> - Use the scheme **"As a *&lt;role&gt;*, I want *&lt;capability&gt;*, so that *&lt;benefit&gt;*."**
>   The benefit ("so that …") explains *why* the story is valuable. If you cannot name a benefit, question whether the story is needed.
> - A story consists of three parts, the "three Cs": the **Card** (the short sentence), the **Conversation** (the details discussed within the team), and the **Confirmation** (the acceptance criteria, which show when the story is done).
> - Check each story against **INVEST**: **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.
> - **Acceptance criteria** must be *specific* and *testable*. Use concrete values (e.g., "CHF 25.00", "two decimal places") and avoid vague words such as "fast", "easy", "correct", or "user-friendly". A good criterion can be turned directly into a test case with an input and an expected output.
> - Write acceptance criteria either as a **checklist** of observable rules or in the **Given–When–Then** structure:
>   *Given* a starting situation, *when* an action happens, *then* a specific, observable result occurs.
> - Include at least one criterion for the **normal case** and one for an **edge case or invalid input** (e.g., a quantity of 0, an empty order, a missing file).
>
> 💡 The stories below are examples for PizzaRP. Replace them with the stories of your own project.

All prices are in Swiss francs (CHF). The examples use the following menu from `menu.txt`:

| No. | Pizza | Size | Unit price |
|-----|-------|------|-----------:|
| 1 | Margherita | Medium | CHF 12.50 |
| 2 | Salami | Large | CHF 15.00 |
| 3 | Funghi | Small | CHF 9.00 |
| 4 | Hawaii | Medium | CHF 14.00 |
| 5 | Diavola | Large | CHF 17.50 |

---

#### Beispiel: Show the products

**As a** customer, **I want** to see a list of all available products with their price, **so that** I can decide what to order.

**Acceptance criteria**
- The menu is displayed when the staff member selects option `1` ("Show menu") in the main menu.
- The menu is also displayed automatically before a new order is started (option `2`).
- Each pizza is shown on its own line in the format `<No>. <Name> (<Size>) - CHF <Price>`, e.g., `1. Margherita (Medium) - CHF 12.50`.
- The numbering starts at `1` and follows the order of the lines in `menu.txt`.
- All prices are displayed with exactly two decimal places.
- *Given* `menu.txt` contains the five pizzas listed above, *when* the menu is displayed, *then* exactly five numbered lines are shown, from `1. Margherita (Medium) - CHF 12.50` to `5. Diavola (Large) - CHF 17.50`.

---

#### US-01: View products

**As a** customer, **I want** to see all available products with their names, prices and availability, **so that** I can decide what I want to buy.

**Acceptance criteria**

- All products are displayed with name and price.
- Each product can be clearly identified (e.g. by a number or its name).
- Products that are out of stock are marked as unavailable.

---

#### US-02: Select product and add it to the cart

**As a** customer, **I want** to select a product, enter a quantity and add it to my cart, **so that** I can prepare my order.

**Acceptance criteria**

- The customer can select an available product; an invalid selection is rejected with an appropriate message.
- The quantity must be greater than zero; an invalid quantity is rejected.
- If the requested quantity (including items already in the cart) is higher than the available stock, an error message is shown and the cart remains unchanged.
- A valid product and quantity are added to the cart.
- The customer can add further products afterwards.

---

#### US-03: View cart and total price

**As a** customer, **I want** to view my shopping cart and the total price, **so that** I can review my order before paying.

**Acceptance criteria**

- All products in the cart are displayed with quantity and price.
- An empty cart is indicated to the customer.
- The total is calculated from price × quantity of all cart items.
- The total is displayed in CHF with two decimal places.

---

#### US-04: Pay for order

**As a** customer, **I want** to pay for the items in my cart, **so that** my order is completed.

**Acceptance criteria**

- The customer can start the payment from the cart; an empty cart cannot be paid.
- The total amount is shown and the customer must confirm the payment (e.g. "yes/no").
- Before the order is completed, the stock is checked again; if a product is no longer available in the requested quantity, the payment is rejected with an error message.
- After successful payment, the order is saved and the cart is emptied.

---

#### US-05: Receive invoice

**As a** customer, **I want** to receive an invoice after my payment, **so that** I have proof of what I bought and paid.

**Acceptance criteria**

- An invoice is displayed automatically after a successful payment.
- The invoice lists all purchased products with quantity, unit price and line total.
- The invoice shows the total amount in CHF with two decimal places.
- The invoice contains a unique invoice number (and optionally the date).

---

#### US-06: Manage products

**As an** owner, **I want** to add, edit the price of and remove products, **so that** the product range is always up to date.

**Acceptance criteria**

- The owner can add a new product with a name, a price and an initial stock; invalid input (e.g. empty name, price ≤ 0) is rejected.
- The owner can select an existing product and change its price; the new price must be greater than zero.
- The owner can select an existing product and remove it; the product is no longer displayed to customers.
- An invalid selection does not change or remove any other product.
- Changes are immediately visible in the product list.

---

#### US-07: Manage stock levels

**As an** owner, **I want** to see the current stock of all products and adjust it when new goods arrive, **so that** I know what is running low and customers can order products again.

**Acceptance criteria**

- All products are displayed with their current stock; products with zero stock are clearly marked.
- The owner can select an existing product and enter the delivered quantity.
- The quantity must be greater than zero; an invalid quantity is rejected.
- The delivered quantity is added to the current stock.
- The displayed stock always reflects the latest orders and restocks.

---

#### US-08: Reduce stock automatically

**As an** owner, **I want** the stock to be reduced automatically with every completed order, **so that** the inventory is always correct without manual work.

**Acceptance criteria**

- After a successful payment, the stock of each ordered product is reduced by the ordered quantity.
- The stock is never reduced below zero.
- The stock is not changed if the payment is cancelled or rejected.
- The new stock is immediately visible to customers and the owner.

---

#### US-09: Keep a sales record

**As an** owner, **I want** each completed order to be saved as a numbered invoice file and to see all orders with their totals, **so that** I have a permanent record of all sales.

**Acceptance criteria**

- After each successful payment, the order is saved as an invoice file with a unique, consecutive invoice number (e.g. `invoice_0001.txt`).
- The file contains the ordered products with quantity, unit price, line total and the order total in CHF.
- The owner can view a list of all completed orders with invoice number and total.
- The owner can see the total revenue of all orders.
- Cancelled or rejected payments are not saved as orders.

---


**Use cases:**
- Show Menu (from `menu.txt`)
- Create Order (choose pizzas)
- Show Current Order and Total
- Print Invoice (to `invoice_xxx.txt`)

---

## ✅ Project Requirements

Each app must meet the following three criteria in order to be accepted (see also the official project guidelines PDF on Moodle):

1. Interactive app (console input)
2. Data validation (input checking)
3. File processing (read/write)

---

### 1. Interactive App (Console Input)

> 🚧 In this section, document how your project fulfills each criterion.  
---
The application interacts with the user via the console. Users can:
- View the pizza menu
- Select pizzas and quantities
- See the running total
- Receive an invoice generated as a file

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

---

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

### 📂 Repository Structure
```text
PizzaRP/
├── main.py             # main program logic (console application)
├── menu.txt            # pizza menu (input data file)
├── invoice_001.txt     # example of a generated invoice (output file)
├── docs/               # optional screenshots or project documentation
└── README.md           # project description and milestones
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
| Student A  | Menu reading (file input) and displaying menu|
| Student B  | Order logic and data validation              |
| Student C  | Invoice generation (file output) and slides  |
