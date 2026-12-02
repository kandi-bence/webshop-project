import getpass
import os

from openpyxl import Workbook, load_workbook

from data.basic.generator import generate_data
from data.basic.handler import csv_dict, my_json, my_xlsx

OUTPUT_DIR = "output"


def report(label: str, ok: bool) -> None:
    print(f"{label}: {'OK' if ok else 'HIBA'}")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    shops, products, customers = generate_data(5)
    print(f"Generálva: {len(shops)} bolt, {len(products)} termék, {len(customers)} vásárló\n")


    csv_dict.write_shops(shops, OUTPUT_DIR)
    csv_dict.write_products(products, OUTPUT_DIR)
    csv_dict.write_customers(customers, OUTPUT_DIR)
    report("CSV shops", csv_dict.read_shops(OUTPUT_DIR) == shops)
    report("CSV products", csv_dict.read_products(OUTPUT_DIR) == products)
    report("CSV customers", csv_dict.read_customers(OUTPUT_DIR) == customers)


    my_json.write_shops(shops, OUTPUT_DIR)
    my_json.write_products(products, OUTPUT_DIR)
    my_json.write_customers(customers, OUTPUT_DIR)
    report("JSON shops", my_json.read_shops(OUTPUT_DIR) == shops)
    report("JSON products", my_json.read_products(OUTPUT_DIR) == products)
    report("JSON customers", my_json.read_customers(OUTPUT_DIR) == customers)


    xlsx_path = os.path.join(OUTPUT_DIR, "data.xlsx")
    workbook = Workbook()
    workbook.remove(workbook.active)
    my_xlsx.write_shops(shops, workbook)
    my_xlsx.write_products(products, workbook)
    my_xlsx.write_customers(customers, workbook)
    workbook.save(xlsx_path)

    loaded = load_workbook(xlsx_path)
    report("XLSX shops", my_xlsx.read_shops(loaded) == shops)
    report("XLSX products", my_xlsx.read_products(loaded) == products)
    report("XLSX customers", my_xlsx.read_customers(loaded) == customers)


    if input("\nOracle adatbázis tesztelése? (i/n): ").strip().lower() == "i":
        from data.basic.handler import sql

        user = input("Felhasználónév: ")
        password = input("Jelszó: ")
        connection = sql.connect(user, password)
        try:
            sql.create_tables(connection)
            sql.write_shops(shops, connection)
            sql.write_products(products, connection)
            sql.write_customers(customers, connection)

            report("SQL shops", sql.read_shops(connection) == shops)
            report("SQL products", sql.read_products(connection) == sorted(products, key=lambda p: p.barcode))
            report("SQL customers", sql.read_customers(connection) == customers)
        finally:
            connection.close()


if __name__ == "__main__":
    main()