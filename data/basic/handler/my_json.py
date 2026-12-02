import json
import os
from dataclasses import asdict

from data.basic.model_dataclasses import Shop, Customer, Product


def write_shops(shops: list[Shop], path: str) -> None:
    full_path = os.path.join(path, "shops.json")

    with open(full_path, "w", encoding="utf-8") as file:
        json.dump([asdict(shop) for shop in shops], file, ensure_ascii=False, indent=4)

def read_shops(path: str) -> list[Shop]:
    full_path = os.path.join(path, "shops.json")

    with open(full_path, "r", encoding="utf-8") as file:
        rows = json.load(file)

    shops = []
    for row in rows:
        shop = Shop(**row)
        shops.append(shop)

    return shops

def write_products(products: list[Product], path: str) -> None:
    full_path = os.path.join(path, "products.json")

    with open(full_path, "w", encoding="utf-8") as file:
        json.dump([asdict(product) for product in products], file, ensure_ascii=False, indent=4)


def read_products(path: str) -> list[Product]:
    full_path = os.path.join(path, "products.json")

    with open(full_path, "r", encoding="utf-8") as file:
        rows = json.load(file)

    products = []
    for row in rows:
        product = Product(**row)
        products.append(product)

    return products


def write_customers(customers: list[Customer], path: str) -> None:
    full_path = os.path.join(path, "customers.json")

    with open(full_path, "w", encoding="utf-8") as file:
        json.dump([asdict(customer) for customer in customers], file, ensure_ascii=False, indent=4)


def read_customers(path: str) -> list[Customer]:
    full_path = os.path.join(path, "customers.json")

    with open(full_path, "r", encoding="utf-8") as file:
        rows = json.load(file)

    customers = []
    for row in rows:
        customer = Customer(**row)
        customers.append(customer)

    return customers