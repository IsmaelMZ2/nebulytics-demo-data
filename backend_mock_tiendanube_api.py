from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Mock Tiendanube API")

products = pd.read_csv("../data/products.csv")
orders = pd.read_csv("../data/orders.csv")
customers = pd.read_csv("../data/customers.csv")

@app.get("/")
def root():
    return {"service": "Mock Tiendanube API"}

@app.get("/products")
def get_products():
    return products.to_dict(orient="records")

@app.get("/orders")
def get_orders():
    return orders.to_dict(orient="records")

@app.get("/customers")
def get_customers():
    return customers.to_dict(orient="records")