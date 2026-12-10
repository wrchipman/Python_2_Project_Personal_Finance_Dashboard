"""Homework 3a, Assignment 3: recipe box callbacks."""

recipes = [
    {"name": "Chili", "minutes": 90, "course": "dinner"},
    {"name": "Flan", "minutes": 50, "course": "dessert"},
    {"name": "Pad Thai", "minutes": 30, "course": "dinner"},
    {"name": "Brownies", "minutes": 40, "course": "dessert"},
]


def transform_all(items, fn):
    results = []
    for item in items:
        results.append(fn(item))
    return results


def first_where(items, test):
    for item in items:
        if test(item):
            return item
    return None


def get_name(recipe):
    return recipe["name"]


def get_hours(recipe):
    return round(recipe["minutes"] / 60, 1)


def is_dessert(recipe):
    return recipe["course"] == "dessert"


print(transform_all(recipes, get_name))
print(transform_all(recipes, get_hours))
print(first_where(recipes, is_dessert))
print(first_where(recipes, lambda recipe: False))

# Output, Python 3.10.12:
# ['Chili', 'Flan', 'Pad Thai', 'Brownies']
# [1.5, 0.8, 0.5, 0.7]
# {'name': 'Flan', 'minutes': 50, 'course': 'dessert'}
# None
