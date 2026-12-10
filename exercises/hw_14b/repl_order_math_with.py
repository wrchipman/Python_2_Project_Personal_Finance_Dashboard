"""Homework 14b, Assignment 2: ordering, arithmetic, in-place, and with."""
from functools import total_ordering


def attempt(label, call):
    try:
        print(label, "->", call())
    except TypeError as error:
        print(label, "-> TypeError:", error)


# 1. sum() starts at 0, so the int is on the left and Cup is on the right.
class Cup:
    def __init__(self, ounces):
        self.ounces = ounces

    def __add__(self, other):
        if not isinstance(other, Cup):
            return NotImplemented
        return Cup(self.ounces + other.ounces)


attempt("cup + 5", lambda: Cup(8) + 5)
attempt("sum", lambda: sum([Cup(8), Cup(12)]))


# 2. __lt__ covers sorted, max, < and > (reflected), but not <=.
class Ticket:
    def __init__(self, number):
        self.number = number

    def __lt__(self, other):
        if not isinstance(other, Ticket):
            return NotImplemented
        return self.number < other.number


a, b = Ticket(1), Ticket(2)
attempt("sorted", lambda: [t.number for t in sorted([b, a])])
attempt("max", lambda: max(a, b).number)
attempt("a < b", lambda: a < b)
attempt("a > b", lambda: a > b)
attempt("a <= b", lambda: a <= b)

total_ordering(Ticket)
# Without __eq__, equality is identity, so two matching tickets are not <=.
attempt("same values <=", lambda: Ticket(1) <= Ticket(1))
Ticket.__eq__ = lambda self, other: self.number == other.number
attempt("with __eq__ <=", lambda: Ticket(1) <= Ticket(1))


# 3. Without __iadd__, += builds a new object and rebinds the one name.
class Jar:
    def __init__(self, coins):
        self.coins = coins

    def __add__(self, n):
        return Jar(self.coins + n)


one = two = Jar(1)
one += 5
print(one.coins, two.coins, one is two)


def iadd(self, n):
    self.coins += n
    return self


Jar.__iadd__ = iadd
one = two = Jar(1)
one += 5
print(one.coins, two.coins, one is two)


def iadd_no_return(self, n):
    self.coins += n


Jar.__iadd__ = iadd_no_return
one = Jar(1)
one += 5
print(one)


# 4. Returning True swallows the exception; False lets it travel on.
class Door:
    swallow = True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return self.swallow


with Door():
    raise ValueError("boom")
print("carried on after True")

Door.swallow = False
try:
    with Door():
        raise ValueError("boom")
except ValueError as error:
    print("reached the caller:", error)

Door.__enter__ = lambda self: None
with Door() as name:
    print(name)

# Output, Python 3.10.12:
# cup + 5 -> TypeError: unsupported operand type(s) for +: 'Cup' and 'int'
# sum -> TypeError: unsupported operand type(s) for +: 'int' and 'Cup'
# sorted -> [1, 2]
# max -> 2
# a < b -> True
# a > b -> False
# a <= b -> TypeError: '<=' not supported between instances of 'Ticket' and 'Ticket'
# same values <= -> False
# with __eq__ <= -> True
# 6 1 False
# 6 6 True
# None
# carried on after True
# reached the caller: boom
# None
