"""Homework 5b, Assignment 2: settings, state, and stack order."""
import functools


# 1. Without parentheses, convert_cups itself is passed in as the "note".
def with_note(note):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(note)
            return func(*args, **kwargs)

        return wrapper

    return decorator


@with_note("metric")
def convert_cups(amount):
    return amount * 240


print(convert_cups(2))


@with_note
def convert_cups(amount):
    return amount * 240


# Calling it now runs decorator(2), which only builds and returns a wrapper.
print(convert_cups(2))


# 2. State created at decoration time survives; state inside the wrapper resets.
def counted_outside():
    def decorator(func):
        count = [0]

        def wrapper():
            count[0] += 1
            print("outside:", count[0])
            return func()

        return wrapper

    return decorator


def counted_inside():
    def decorator(func):
        def wrapper():
            count = [0]
            count[0] += 1
            print("inside:", count[0])
            return func()

        return wrapper

    return decorator


for factory in (counted_outside, counted_inside):
    @factory()
    def ping():
        return None

    for _ in range(3):
        ping()


# 3. The top decorator is the outermost wrapper, so its message prints first.
def first(func):
    def wrapper():
        print("first")
        return func()

    return wrapper


def second(func):
    def wrapper():
        print("second")
        return func()

    return wrapper


@first
@second
def hello():
    return None


hello()


@second
@first
def hello():
    return None


hello()

# Output, Python 3.10.12:
# metric
# 480
# <function with_note.<locals>.decorator.<locals>.wrapper at 0x7f73434e7be0>
# outside: 1
# outside: 2
# outside: 3
# inside: 1
# inside: 1
# inside: 1
# first
# second
# second
# first
