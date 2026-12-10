from contextlib import contextmanager


class BookingError(Exception):
    pass


@contextmanager
def open_sheet(name):
    print(f"{name}: sheet open")
    yield
    print(f"{name}: sheet closed")


def parse_spots(text):
    try:
        return int(text)
    except ValueError:
        raise BookingError("Spots must be a whole number.")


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
