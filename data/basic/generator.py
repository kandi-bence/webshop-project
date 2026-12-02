import random

from faker import Faker

from data.basic.model_dataclasses import Shop, Product, Customer

CATEGORIES = ["pizza", "hamburger", "gyros", "kínai", "pékség", "kávézó", "sushi", "desszert"]

PRODUCT_NAMES = [
    "Margherita pizza", "Sonkás pizza", "Cheeseburger", "Dupla hamburger",
    "Gyros tál", "Gyros pitában", "Csirkés rizs", "Sült tészta", "Sushi szett",
    "Croissant", "Kakaós csiga", "Cappuccino", "Latte", "Palacsinta", "Brownie",
]


def generate_shops(n: int, locale: str = "hu_HU", unique: bool = False) -> list[Shop]:
    assert n > 0

    fake = Faker(locale)
    generator = fake.unique if unique else fake

    return [Shop(
        "S-" + str(i).zfill(4),
        generator.company(),
        fake.city(),
        random.choice(CATEGORIES)) for i in range(n)]


def generate_products(n: int, shops: list[Shop], sale_ratio: float = 0.2,
                      min_price: int = 500, max_price: int = 10000,
                      locale: str = "hu_HU") -> list[Product]:
    assert n > 0
    assert len(shops) > 0
    assert 0 <= sale_ratio <= 1
    assert 0 < min_price <= max_price

    fake = Faker(locale)
    products = []

    for _ in range(n):
        discount = random.randint(5, 30) if random.random() < sale_ratio else 0
        products.append(Product(
            int(fake.unique.ean13(leading_zero=False)),
            random.choice(shops).id,
            random.choice(PRODUCT_NAMES),
            random.randrange(min_price, max_price + 1, 10),
            discount))

    return products


def generate_customers(n: int, products: list[Product], coupon_ratio: float = 0.3,
                       max_cart_size: int = 5, min_age: int = 18, max_age: int = 80,
                       locale: str = "hu_HU", unique: bool = False) -> list[Customer]:
    assert n > 0
    assert 0 <= coupon_ratio <= 1
    assert max_cart_size >= 0
    assert 0 <= min_age <= max_age

    fake = Faker(locale)
    generator = fake.unique if unique else fake
    customers = []

    for i in range(n):
        cart_size = random.randint(0, min(max_cart_size, len(products)))
        chosen = random.sample(products, cart_size)
        coupon = random.randint(5, 30) if random.random() < coupon_ratio else 0
        customers.append(Customer(
            "C-" + str(i).zfill(4),
            generator.name(),
            generator.email(),
            fake.city(),
            random.randint(min_age, max_age),
            ";".join(str(p.barcode) for p in chosen),
            coupon))

    return customers


def generate_data(n: int) -> tuple[list[Shop], list[Product], list[Customer]]:
    shops = generate_shops(n)
    products = generate_products(n * 3, shops)
    customers = generate_customers(n, products)
    return shops, products, customers



