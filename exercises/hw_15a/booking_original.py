class BookingError(Exception):
    pass


def reserve(spots):
    try:
        if spots <= 0:
            raise BookingError("No spots left.")
        return spots - 1
    except BookingError:
        return False


def book(spots_text):
    try:
        spots = int(spots_text)
        return reserve(spots)
    except Exception as err:
        print("Unexpected:", type(err).__name__)
    except BookingError as err:
        print("Booking failed:", err)
