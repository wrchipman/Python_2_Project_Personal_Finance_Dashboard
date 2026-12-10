# members.py
from limits import MAX_LOANS
from loans import count_loans


def describe(name):
    return name + " has " + str(count_loans()) + " of " + str(MAX_LOANS)
