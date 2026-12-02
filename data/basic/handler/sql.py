import oracledb
from oracledb import Connection, DatabaseError

from data.basic.model_dataclasses import Shop, Product, Customer

DSN = "codd.inf.unideb.hu:1521/ora21cp.inf.unideb.hu"


def connect(user: str, password: str) -> Connection:
    return oracledb.connect(user=user, password=password, dsn=DSN)


def create_tables(connection: Connection) -> None:
    cursor = connection.cursor()

    # Törlés: előbb a külső kulcsot tartalmazó táblák, utána a shops
    for table in ("products", "customers", "shops"):
        try:
            cursor.execute(f"DROP TABLE {table} CASCADE CONSTRAINTS PURGE")
        except DatabaseError:
            pass

    cursor.execute("""
        CREATE TABLE shops (
            id VARCHAR2(10) PRIMARY KEY,
            name VARCHAR2(200),
            city VARCHAR2(100),
            category VARCHAR2(50)
        )
        """)

    cursor.execute("""
        CREATE TABLE products (
            barcode NUMBER(13) PRIMARY KEY,
            shop_id VARCHAR2(10) NOT NULL,
            name VARCHAR2(200),
            price NUMBER(10),
            discount NUMBER(3),
            CONSTRAINT fk_products_shop FOREIGN KEY (shop_id) REFERENCES shops (id)
        )
        """)

    cursor.execute("""
        CREATE TABLE customers (
            id VARCHAR2(10) PRIMARY KEY,
            name VARCHAR2(200),
            email VARCHAR2(200),
            city VARCHAR2(100),
            age NUMBER(3),
            cart VARCHAR2(2000),
            coupon NUMBER(3)
        )
        """)

    connection.commit()


def write_shops(shops: list[Shop], connection: Connection) -> None:
    cursor = connection.cursor()
    cursor.executemany(
        "INSERT INTO shops (id, name, city, category) VALUES (:1, :2, :3, :4)",
        [(s.id, s.name, s.city, s.category) for s in shops])
    connection.commit()


def read_shops(connection: Connection) -> list[Shop]:
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, city, category FROM shops ORDER BY id")
    return [Shop(row[0], row[1], row[2], row[3]) for row in cursor.fetchall()]


def write_products(products: list[Product], connection: Connection) -> None:
    cursor = connection.cursor()
    cursor.executemany(
        "INSERT INTO products (barcode, shop_id, name, price, discount) VALUES (:1, :2, :3, :4, :5)",
        [(p.barcode, p.shop_id, p.name, p.price, p.discount) for p in products])
    connection.commit()


def read_products(connection: Connection) -> list[Product]:
    cursor = connection.cursor()
    cursor.execute("SELECT barcode, shop_id, name, price, discount FROM products ORDER BY barcode")
    return [Product(int(row[0]), row[1], row[2], int(row[3]), int(row[4]))
            for row in cursor.fetchall()]


def write_customers(customers: list[Customer], connection: Connection) -> None:
    cursor = connection.cursor()
    cursor.executemany(
        "INSERT INTO customers (id, name, email, city, age, cart, coupon) "
        "VALUES (:1, :2, :3, :4, :5, :6, :7)",
        [(c.id, c.name, c.email, c.city, c.age, c.cart, c.coupon) for c in customers])
    connection.commit()


def read_customers(connection: Connection) -> list[Customer]:
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, email, city, age, cart, coupon FROM customers ORDER BY id")
    return [Customer(row[0], row[1], row[2], row[3], int(row[4]), row[5] or "", int(row[6]))
            for row in cursor.fetchall()]