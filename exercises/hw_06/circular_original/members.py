# members.py
from loans import count_loans
MAX_LOANS = 3


def describe(name):
    return name + " has " + str(count_loans()) + " of " + str(MAX_LOANS)
