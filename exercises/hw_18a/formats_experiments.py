"""Homework 18a, Assignment 2: what CSV and JSON do to your data.

Results and reasons only. The prediction in each entry is the student's own.
"""
import csv
import json

# 1. The name with a comma is wrapped in quotes so it stays one field.
with open("rows.csv", "w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=["name", "qty"])
    writer.writeheader()
    writer.writerow({"name": "Fern, Boston", "qty": 2})
    writer.writerow({"name": "Aloe", "qty": 3})
with open("rows.csv") as handle:
    print(handle.read(), end="")

# 2. Every CSV value comes back as text, so + joins the strings.
with open("rows.csv", newline="") as handle:
    rows = list(csv.DictReader(handle))
print(repr(rows[0]["qty"] + rows[1]["qty"]))

# 3. An extra key raises; a missing key is written as an empty field.
with open("more.csv", "w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=["name", "qty"])
    try:
        writer.writerow({"name": "Ivy", "qty": 1, "color": "green"})
    except ValueError as error:
        print("ValueError:", error)
    writer.writerow({"name": "Ivy"})
with open("more.csv") as handle:
    print(repr(handle.read()))

# 4. JSON has no tuple, so it comes back as a list; True and None survive.
back = json.loads(json.dumps({"t": (1, 2), "b": True, "n": None}))
print({key: type(value).__name__ for key, value in back.items()})

# 5. JSON keys are always strings.
text = json.dumps({1: "one"})
print(text, json.loads(text))

# 6. A set has no JSON form.
try:
    json.dumps({1, 2})
except TypeError as error:
    print("TypeError:", error)

# Output, Python 3.10.12:
# name,qty
# "Fern, Boston",2
# Aloe,3
# '23'
# ValueError: dict contains fields not in fieldnames: 'color'
# 'Ivy,\n'
# {'t': 'list', 'b': 'bool', 'n': 'NoneType'}
# {"1": "one"} {'1': 'one'}
# TypeError: Object of type set is not JSON serializable
