"""Homework 1b, Assignment 2: functions and dictionaries."""


def summarize_ingredient(ingredient):
    return f"{ingredient['quantity']} - {ingredient['aisle']}"


def total_quantity(ingredients):
    total = 0.0
    for ingredient in ingredients:
        total += ingredient["quantity"]
    return total


def name_and_quantity(ingredient):
    return ingredient["name"], ingredient["quantity"]


flour = {"name": "Flour", "quantity": 2.5, "aisle": "Baking", "note": "bread flour"}

# 1.
summary = summarize_ingredient(flour)
print(repr(summary), type(summary).__name__)

# 2.
item = dict(flour)
print(item.get("aisle", "Unsorted"))
print(item.pop("aisle"))
print(item.get("aisle", "Unsorted"))

# 3.
for key, value in flour.items():
    print(f"{key}: {value}")

# 4.
print(total_quantity([{"quantity": 10.0}, {"quantity": 5.5}, {"quantity": 4.5}]))

# 5.
name, quantity = name_and_quantity(flour)
print(name, type(name).__name__, quantity, type(quantity).__name__)

# 6.
# Aisles already visited: set, because each value is kept once.
# Ingredient names with quantities: dictionary, because you look a value up by name.
# Recipe steps: list, because order matters.
# A fixed name and quantity pair: tuple, because it cannot be changed.

# Output, Python 3.10.12:
# '2.5 - Baking' str
# Baking
# Baking
# Unsorted
# name: Flour
# quantity: 2.5
# aisle: Baking
# note: bread flour
# 20.0
# Flour str 2.5 float
