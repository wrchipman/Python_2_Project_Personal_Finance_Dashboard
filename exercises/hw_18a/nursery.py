"""Homework 18a, Assignment 3: a plant nursery saved two ways."""
import csv
import json

FIELDS = ["name", "pot_size", "price"]


def save_stock(rows, path):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def load_stock(path):
    with open(path, newline="") as handle:
        return [
            {"name": row["name"],
             "pot_size": int(row["pot_size"]),
             "price": float(row["price"])}
            for row in csv.DictReader(handle)
        ]


def save_stock_json(rows, path):
    with open(path, "w") as handle:
        json.dump(rows, handle, indent=2)


def load_stock_json(path):
    with open(path) as handle:
        return json.load(handle)


stock = [
    {"name": "Fern, Boston", "pot_size": 6, "price": 12.5},
    {"name": "Aloe", "pot_size": 4, "price": 8.0},
    {"name": "Basil", "pot_size": 3, "price": 4.25},
]
save_stock(stock, "stock.csv")
save_stock_json(stock, "stock.json")
from_csv = load_stock("stock.csv")
from_json = load_stock_json("stock.json")
print(from_csv == from_json)
print(from_csv[0])

# Output, Python 3.10.12:
# True
# {'name': 'Fern, Boston', 'pot_size': 6, 'price': 12.5}
