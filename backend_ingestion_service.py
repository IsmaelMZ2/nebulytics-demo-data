import requests
import pandas as pd

BASE_URL = "http://localhost:8000"

def fetch_products():

    r = requests.get(f"{BASE_URL}/products")
    data = r.json()

    return pd.DataFrame(data)


def fetch_orders():

    r = requests.get(f"{BASE_URL}/orders")
    data = r.json()

    return pd.DataFrame(data)


def fetch_customers():

    r = requests.get(f"{BASE_URL}/customers")
    data = r.json()

    return pd.DataFrame(data)


if __name__ == "__main__":

    products = fetch_products()
    orders = fetch_orders()
    customers = fetch_customers()

    print("Products:", products.shape)
    print("Orders:", orders.shape)
    print("Customers:", customers.shape)