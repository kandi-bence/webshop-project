from data.basic.model_dataclasses import Product, Customer
import random


def final_price(product: Product, customer: Customer)->float:
    price= product.price*(1-product.discount /100)
    price= customer.coupon*(1-customer.coupon/ 100)
    return round(price,2)
