"""Homework 16b, Assignment 3: the lending script, fixed."""


def can_lend(on_shelf, wanted):
    left = on_shelf - wanted
    return left >= 0


print(can_lend(5, 2))
print(can_lend(2, 5))

# Output, Python 3.10.12:
# True
# False
