"""Homework 17b, Assignment 2: generator functions and iteration."""


# 1.
def one_to_five():
    for n in range(1, 6):
        yield n


numbers = one_to_five()
for _ in range(5):
    print(next(numbers), end=" ")
print()
try:
    next(numbers)
except StopIteration:
    print("sixth call: StopIteration")


# 2. Calling the function prints nothing; each next() runs up to a yield.
def chatty():
    print("before first yield")
    yield 1
    print("between yields")
    yield 2


print("calling")
talker = chatty()
print("called")
print(next(talker))
print(next(talker))

# 3. A list is iterable but is not an iterator.
words = ["oak", "elm", "fir"]
try:
    next(words)
except TypeError as error:
    print("TypeError:", error)
walker = iter(words)
print(next(walker), next(walker), next(walker))
try:
    next(walker)
except StopIteration:
    print("StopIteration")

# 4. A generator is its own iterator, so a second loop starts at the end.
gen = one_to_five()
print(iter(gen) is gen, iter(words) is words)
print([n for n in gen])
print([n for n in gen])

# Output, Python 3.10.12:
# 1 2 3 4 5
# sixth call: StopIteration
# calling
# called
# before first yield
# 1
# between yields
# 2
# TypeError: 'list' object is not an iterator
# oak elm fir
# StopIteration
# True False
# [1, 2, 3, 4, 5]
# []
