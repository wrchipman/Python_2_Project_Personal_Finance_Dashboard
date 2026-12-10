"""Homework 3b, Assignment 2: truthiness, filter(), reduce(), and builders."""
from functools import reduce

# 1. Only truthy values survive.
print(list(filter(None, [0, 1, "", "a", [], [0], None, 2.5])))

# 2. A length of 0 counts as False and any other length as True.
print(list(filter(len, ["", "ab", "", "c"])))


# 3. Only the empty list needs a starting value: there is nothing to start from.
def longer_word(a, b):
    return a if len(a) > len(b) else b


print(reduce(longer_word, ["fig", "banana", "kiwi"]))
print(reduce(longer_word, ["fig"]))
try:
    reduce(longer_word, [])
except TypeError as error:
    print("TypeError:", error)


# 4. make_at_least(3) returns a function, which is truthy, so both numbers survive.
def make_at_least(limit):
    def test(number):
        return number >= limit

    return test


over_ten = make_at_least(10)
print(over_ten(12), over_ten(7))
print(list(filter(make_at_least, [3, 12])))

# Output, Python 3.10.12:
# [1, 'a', [0], 2.5]
# ['ab', 'c']
# banana
# fig
# TypeError: reduce() of empty iterable with no initial value
# True False
# [3, 12]
