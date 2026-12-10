"""Homework 17a, Assignment 2: comprehensions and generator expressions."""
import sys

# 1. A generator is used up after one pass, so the second loop does nothing.
as_list = [n * 2 for n in range(5)]
as_gen = (n * 2 for n in range(5))
print(type(as_list).__name__, type(as_gen).__name__)
print("first:", [v for v in as_gen])
print("second:", [v for v in as_gen])

# 2. The list grows with the data; the generator object stays the same size.
print(sum([x * 2 for x in range(1000)]), sum(x * 2 for x in range(1000)))
for size in (1000, 100000):
    print(size, sys.getsizeof([x * 2 for x in range(size)]),
          sys.getsizeof(x * 2 for x in range(size)))

# 3. A key: value pair is not allowed in a generator expression.
print({n: n * n for n in range(1, 4)})
print({n: n * n for n in range(1, 6)})
try:
    compile("(n: n * n for n in range(1, 6))", "<line>", "eval")
except SyntaxError as error:
    print("SyntaxError:", error.msg)

# 4. A comprehension keeps the last value per key; the loop adds them up.
pairs = [("ana", 1), ("ben", 2), ("ana", 5)]
print({name: value for name, value in pairs})
totals = {}
for name, value in pairs:
    totals[name] = totals.get(name, 0) + value
print(totals)

# Output, Python 3.10.12:
# list generator
# first: [0, 2, 4, 6, 8]
# second: []
# 999000 999000
# 1000 8856 104
# 100000 800984 104
# {1: 1, 2: 4, 3: 9}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# SyntaxError: invalid syntax
# {'ana': 5, 'ben': 2}
# {'ana': 6, 'ben': 2}
