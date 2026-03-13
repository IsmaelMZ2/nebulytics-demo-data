import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()

os.makedirs("data", exist_ok=True)

NUM_PRODUCTS = 200
NUM_CUSTOMERS = 2000
NUM_ORDERS = 10000

categories = ["Ropa", "Calzado", "Accesorios", "Electrónica"]

# -------------------
# PRODUCTS
# -------------------

products = []

for i in range(NUM_PRODUCTS):

    price = round(random.uniform(10, 200), 2)
    cost = round(price * random.uniform(0.3, 0.6), 2)

    products.append({
        "product_id": f"P{i+1:04}",
        "name": fake.word().capitalize() + " " + fake.word(),
        "category": random.choice(categories),
        "price": price,
        "cost": cost,
        "created_at": fake.date_between(start_date="-1y", end_date="today"),
        "active": True
    })

products_df = pd.DataFrame(products)
products_df.to_csv("data/products.csv", index=False)

# -------------------
# CUSTOMERS
# -------------------

customers = []

for i in range(NUM_CUSTOMERS):

    customers.append({
        "customer_id": f"C{i+1:05}",
        "email": fake.email(),
        "created_at": fake.date_between(start_date="-2y", end_date="today"),
        "country": fake.country(),
        "city": fake.city()
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv("data/customers.csv", index=False)

# -------------------
# ORDERS
# -------------------

orders = []
order_items = []

start_date = datetime(2024,1,1)

for i in range(NUM_ORDERS):

    order_id = f"O{i+1:06}"
    customer = random.choice(customers_df.customer_id.values)

    order_date = start_date + timedelta(days=random.randint(0,365))

    product = random.choice(products_df.product_id.values)
    quantity = random.randint(1,3)

    price = float(products_df.loc[
        products_df.product_id == product, "price"
    ].values[0])

    subtotal = quantity * price
    discount = random.choice([0,0,0,5,10])
    shipping = random.choice([0,5,10])

    total = subtotal - discount + shipping

    orders.append({
        "order_id": order_id,
        "customer_id": customer,
        "order_date": order_date,
        "status": "paid",
        "payment_method": random.choice(
            ["credit_card","mercadopago","paypal"]
        ),
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "total": total
    })

    order_items.append({
        "order_item_id": f"OI{i+1:06}",
        "order_id": order_id,
        "product_id": product,
        "quantity": quantity,
        "unit_price": price
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv("data/orders.csv", index=False)

order_items_df = pd.DataFrame(order_items)
order_items_df.to_csv("data/order_items.csv", index=False)

# -------------------
# INVENTORY
# -------------------

inventory = []

for product in products_df.product_id:

    inventory.append({
        "product_id": product,
        "stock_level": random.randint(0,300),
        "reorder_point": random.randint(10,40),
        "last_updated": datetime.now()
    })

inventory_df = pd.DataFrame(inventory)
inventory_df.to_csv("data/inventory.csv", index=False)

# -------------------
# ABANDONED CARTS
# -------------------

carts = []

for i in range(1500):

    carts.append({
        "cart_id": f"AC{i+1:05}",
        "customer_id": random.choice(customers_df.customer_id.values),
        "product_id": random.choice(products_df.product_id.values),
        "created_at": fake.date_between(start_date="-1y", end_date="today"),
        "cart_value": round(random.uniform(20,200),2),
        "recovered": random.choice([True, False, False])
    })

carts_df = pd.DataFrame(carts)
carts_df.to_csv("data/abandoned_carts.csv", index=False)

print("Dataset generado en /data")