"""Homework 15b, Assignment 4: the gym booking code, part 2, fixed."""
from contextlib import contextmanager


class BookingError(Exception):
    pass


@contextmanager
def open_sheet(name):
    print(f"{name}: sheet open")
    try:
        yield
    finally:
        print(f"{name}: sheet closed")


def parse_spots(text):
    try:
        return int(text)
    except ValueError as err:
        raise BookingError("Spots must be a whole number.") from err


def reserve(spots):
    if spots <= 0:
        raise BookingError("No spots left.")
    return spots - 1


def book(spots_text):
    try:
        spots = parse_spots(spots_text)
        with open_sheet("Spin"):
            return reserve(spots)
    except BookingError as err:
        print("Booking failed:", err)


print(book("3"))
book("0")
book("two")
try:
    parse_spots("two")
except BookingError as err:
    print(type(err.__cause__).__name__)

# Output, Python 3.10.12:
# Spin: sheet open
# Spin: sheet closed
# 2
# Spin: sheet open
# Spin: sheet closed
# Booking failed: No spots left.
# Booking failed: Spots must be a whole number.
# ValueError
