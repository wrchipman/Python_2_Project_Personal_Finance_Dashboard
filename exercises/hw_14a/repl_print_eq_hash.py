"""Homework 14a, Assignment 2: printing, equality, and hashing."""


def attempt(label, call):
    try:
        print(label, "->", call())
    except TypeError as error:
        print(label, "-> TypeError:", error)


# 1. With no dunders, text shows the type and address, len() is unsupported,
# and == and "in" compare identity.
class Plain:
    def __init__(self, size):
        self.size = size


a, b = Plain(8), Plain(8)
attempt("str", lambda: str(a))
attempt("repr", lambda: repr(a))
attempt("len", lambda: len(a))
attempt("a == b", lambda: a == b)
attempt("b in [a]", lambda: b in [a])


# 2. print() uses __str__; containers show their items with __repr__.
class Cup:
    def __init__(self, size):
        self.size = size

    def __repr__(self):
        return f"Cup({self.size!r})"

    def __str__(self):
        return f"{self.size} oz cup"


print(Cup(8))
print([Cup(8)])
print({"mine": Cup(8)})


# 3. The guard lets a mismatched type compare unequal instead of crashing.
class Ticket:
    def __init__(self, number):
        self.number = number

    def __eq__(self, other):
        if not isinstance(other, Ticket):
            return NotImplemented
        return self.number == other.number


x, y = Ticket(1), Ticket(1)
print(x == y, x == "1", x in [y])


class Unguarded:
    def __init__(self, number):
        self.number = number

    def __eq__(self, other):
        return self.number == other.number


try:
    Unguarded(1) == "1"
except AttributeError as error:
    print("AttributeError:", error)

# 4. Defining __eq__ removes the default hash. A hash built from a field that
# later changes leaves the object filed under the old value.
attempt("set of tickets", lambda: {x, y})


def by_number(self):
    return hash(self.number)


Ticket.__hash__ = by_number
print(len({x, y}))
tickets = {x}
x.number = 2
print(x in tickets)

# Output, Python 3.10.12:
# str -> <__main__.Plain object at 0x7c8d9b9e3fd0>
# repr -> <__main__.Plain object at 0x7c8d9b9e3fd0>
# len -> TypeError: object of type 'Plain' has no len()
# a == b -> False
# b in [a] -> False
# 8 oz cup
# [Cup(8)]
# {'mine': Cup(8)}
# True False True
# AttributeError: 'str' object has no attribute 'number'
# set of tickets -> TypeError: unhashable type: 'Ticket'
# 1
# False
