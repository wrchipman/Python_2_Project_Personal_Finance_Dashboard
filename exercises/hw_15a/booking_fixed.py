"""Homework 15a, Assignment 4: the gym booking code, fixed."""


class BookingError(Exception):
    pass


def reserve(spots):
    if spots <= 0:
        raise BookingError("No spots left.")
    return spots - 1


def book(spots_text):
    try:
        spots = int(spots_text)
        return reserve(spots)
    except BookingError as err:
        print("Booking failed:", err)
    except Exception as err:
        print("Unexpected:", type(err).__name__)


print(book("3"))
book("0")
book("two")
try:
    reserve(0)
except BookingError:
    print("reserve(0) reached the handler")

# Output, Python 3.10.12:
# 2
# Booking failed: No spots left.
# Unexpected: ValueError
# reserve(0) reached the handler
