"""Homework 5a, Assignment 2: return values and metadata."""
import functools


def announce(func):
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)

    return wrapper


@announce
def convert_cups(amount):
    """Convert cups to millilitres."""
    return amount * 240


# Without wraps, the name and docstring belong to the wrapper.
print(convert_cups.__name__, convert_cups.__doc__)


def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)

    return wrapper


@announce
def convert_cups(amount):
    """Convert cups to millilitres."""
    return amount * 240


print(convert_cups.__name__, convert_cups.__doc__)


def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        func(*args, **kwargs)  # return removed

    return wrapper


@announce
def convert_cups(amount):
    """Convert cups to millilitres."""
    return amount * 240


# The wrapper drops the result, so the caller receives None.
print(convert_cups(2))


def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)

    return wrapper


@announce
def convert_cups(amount):
    """Convert cups to millilitres."""
    return amount * 240


# With the return line back, the result reaches the caller.
print(convert_cups(2))

# Output, Python 3.10.12:
# wrapper None
# convert_cups Convert cups to millilitres.
# calling convert_cups
# None
# calling convert_cups
# 480
