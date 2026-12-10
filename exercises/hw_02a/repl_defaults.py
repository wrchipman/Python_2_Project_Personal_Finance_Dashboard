"""Homework 2a, Assignment 2: defaults, names, and errors."""


def water_log(plant, log=[]):
    log.append(plant)
    return log


# The default list is built once, so it grows with every call.
for plant in ["fern", "ivy", "aloe", "mint"]:
    print(water_log(plant))


def water_log(plant, log=None):
    if log is None:
        log = []
    log.append(plant)
    return log


# With the None sentinel, each call gets a new list.
for plant in ["fern", "ivy", "aloe", "mint"]:
    print(water_log(plant))
mine = []
print(water_log("fern", mine) is mine, mine)


def feed(plant, grams=10, *, organic=False):
    return f"{plant}: {grams} g, organic={organic}"


# 1) organic is keyword-only. 2) positional after keyword is not allowed.
# 3) grams received two values.
for call in ['feed("fern", 5, True)', 'feed(plant="fern", "5")', 'feed("fern", 5, grams=8)']:
    try:
        eval(call)
    except (TypeError, SyntaxError) as error:
        print(f"{call} -> {type(error).__name__}: {getattr(error, 'msg', error)}")

# Output, Python 3.10.12:
# ['fern']
# ['fern', 'ivy']
# ['fern', 'ivy', 'aloe']
# ['fern', 'ivy', 'aloe', 'mint']
# ['fern']
# ['ivy']
# ['aloe']
# ['mint']
# True ['fern']
# feed("fern", 5, True) -> TypeError: feed() takes from 1 to 2 positional arguments but 3 were given
# feed(plant="fern", "5") -> SyntaxError: positional argument follows keyword argument
# feed("fern", 5, grams=8) -> TypeError: feed() got multiple values for argument 'grams'
