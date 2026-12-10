# loans.py
from limits import MAX_LOANS


def count_loans():
    return min(2, MAX_LOANS)
