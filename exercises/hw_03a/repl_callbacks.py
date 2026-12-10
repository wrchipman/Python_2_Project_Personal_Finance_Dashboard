"""Homework 3a, Assignment 2: labels, callbacks, and map()."""

# 1. The first print shows the function object itself.
fn = len
print(fn)
print(fn("hello"), len("hello"))

# 2. Without the final parentheses you get the method, not a result.
cases = {"up": str.upper, "down": str.lower}
print(cases["up"]("Tea"))
print(cases["up"])

# 3. A map object can be consumed only once.
shouted = map(str.upper, ["a", "b"])
print(shouted)
print(list(shouted))
print(list(shouted))

# 4. Assigning to sum hides the built-in until the name is deleted.
sum = 10
try:
    sum([1, 2, 3])
except TypeError as error:
    print("TypeError:", error)
del sum
print(sum([1, 2, 3]))

# Output, Python 3.10.12:
# <built-in function len>
# 5 5
# TEA
# <method 'upper' of 'str' objects>
# <map object at 0x7ff7abfd3fa0>
# ['A', 'B']
# []
# TypeError: 'int' object is not callable
# 6
