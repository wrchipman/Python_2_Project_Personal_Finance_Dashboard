"""Homework 9a, Assignment 2: objects in action."""


class Mug:
    def __init__(self, color, ounces=12):
        self.color = color
        self.ounces = ounces


# 1. Each object holds its own values; the default fills in a missing one.
a = Mug("blue", 16)
b = Mug("red")
print(a.color, a.ounces, b.color, b.ounces)

# 2. Instance attributes belong to one object, so b is unaffected.
a.color = "green"
print(a.color, b.color)


# 3. mug.fill("tea") is Mug.fill(mug, "tea"): the object arrives as self.
def fill(self, drink):
    self.drink = drink
    return True


Mug.fill = fill
print(a.fill("tea"), Mug.fill(a, "tea"))

# 4. print() and str() use __str__; repr() uses __repr__.
# With no __str__, print() falls back to __repr__.
Mug.__str__ = lambda self: f"{self.color} mug"
Mug.__repr__ = lambda self: f"Mug({self.color!r}, {self.ounces})"
print(a)
print(str(a))
print(repr(a))
del Mug.__str__
print(a)

# Output, Python 3.10.12:
# blue 16 red 12
# green red
# True True
# green mug
# green mug
# Mug('green', 16)
# Mug('green', 16)
