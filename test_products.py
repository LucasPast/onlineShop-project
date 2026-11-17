from storage import load_products, load_sales, default_data
from products import check_stock, reduce_stock, find_product, show_products, select_product, restock_product

data = load_products()

show_products(data)
select_product(data)
restock_product(data)
