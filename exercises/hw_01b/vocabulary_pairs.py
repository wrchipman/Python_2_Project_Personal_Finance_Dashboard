"""Homework 1b, Assignment 4: one example line for each pair."""

items = [3, 1, 2]
print(sorted(items), items)                     # sorted() leaves items alone
print(items.sort(), items)                      # .sort() changes it, returns None

record = {"name": "Tea"}
print(record.get("price", 0))                   # record["price"] would raise KeyError


def returns():
    return 1


def prints():
    print(1)


print(returns(), prints())                      # prints() hands back None

original = [1]
alias, copy = original, original.copy()
alias.append(2)
print(original, copy)                           # alias changed it, copy did not

# Output, Python 3.10.12:
# [1, 2, 3] [3, 1, 2]
# None [1, 2, 3]
# 0
# 1
# 1 None
# [1, 2] [1]
