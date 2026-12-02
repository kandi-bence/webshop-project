from dataclasses import astuple, fields

from openpyxl import Workbook

from data.basic.model_dataclasses import Shop, Product, Customer


def write_shops(shops: list[Shop], workbook: Workbook) -> None:
    sheet = workbook.create_sheet("shops")

    sheet.append([f.name for f in fields(Shop)])
    for shop in shops:
        sheet.append(astuple(shop))


def read_shops(workbook: Workbook) -> list[Shop]:
    sheet = workbook["shops"]

    shops = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        shop = Shop(*row)
        shops.append(shop)

    return shops


def write_products(products: list[Product], workbook: Workbook) -> None:
    sheet = workbook.create_sheet("products")

    sheet.append([f.name for f in fields(Product)])
    for product in products:
        sheet.append(astuple(product))


def read_products(workbook: Workbook) -> list[Product]:
    sheet = workbook["products"]

    products = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        product = Product(*row)
        products.append(product)

    return products


def write_customers(customers: list[Customer], workbook: Workbook) -> None:
    sheet = workbook.create_sheet("customers")

    sheet.append([f.name for f in fields(Customer)])
    for customer in customers:
        sheet.append(astuple(customer))


def read_customers(workbook: Workbook) -> list[Customer]:
    sheet = workbook["customers"]

    customers = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        customer_id, name, email, city, age, cart, coupon = row
        customer = Customer(customer_id, name, email, city, age, cart or "", coupon)
        customers.append(customer)

    return customers