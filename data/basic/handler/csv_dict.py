import csv
import os
from dataclasses import fields, asdict
from data.basic.model_dataclasses import Shop, Customer, Product

def write_shops(shops: list[Shop], path: str)->None:
    full_path=os.path.join(path, "shops.csv")
    with open (full_path,"w", newline="", encoding="utf-8") as file:
        writer =csv.DictWriter(file, fieldnames=[f.name for f in fields(Shop)])
        writer.writeheader()
        for shop in shops:
            writer.writerow(asdict(shop))

def read_shops(path: str) -> list[Shop]:
    full_path = os.path.join(path, "shops.csv")

    with open(full_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        shops = []
        for row in reader:
            shop = Shop(**row)
            shops.append(shop)

        return shops
def write_products(products: list[Product], path: str) -> None:
    full_path = os.path.join(path, "products.csv")

    with open(full_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[f.name for f in fields(Product)])
        writer.writeheader()
        for product in products:
            writer.writerow(asdict(product))


def read_products(path: str) -> list[Product]:
    full_path = os.path.join(path, "products.csv")

    with open(full_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        products = []
        for row in reader:
            product = Product(
                barcode=int(row["barcode"]),
                shop_id=row["shop_id"],
                name=row["name"],
                price=int(row["price"]),
                discount=int(row["discount"]))
            products.append(product)

        return products


def write_customers(customers: list[Customer], path: str) -> None:
    full_path = os.path.join(path, "customers.csv")

    with open(full_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[f.name for f in fields(Customer)])
        writer.writeheader()
        for customer in customers:
            writer.writerow(asdict(customer))


def read_customers(path: str) -> list[Customer]:
    full_path = os.path.join(path, "customers.csv")

    with open(full_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        customers = []
        for row in reader:
            customer = Customer(
                id=row["id"],
                name=row["name"],
                email=row["email"],
                city=row["city"],
                age=int(row["age"]),
                cart=row["cart"],
                coupon=int(row["coupon"]))
            customers.append(customer)

        return customers