from dataclasses import dataclass


@dataclass
class Shop:
    id: str
    name: str
    city: str
    category: str

@dataclass
class Product:
    barcode: int
    shop_id: str
    name: str
    price: float
    discount: int = 0

@dataclass
class Customer:
    id: int
    name: str
    email: str
    city: str
    age: int
    cart: str
    coupon: int = 0

    
