"""Homework 4, Assignment 2: closures and late binding."""


# 1. nonlocal lets the inner function rebind the total each keeper holds.
def make_score_keeper(points_per_goal):
    total = 0

    def score():
        nonlocal total
        total += points_per_goal
        return total

    return score


keeper = make_score_keeper(3)
print([keeper() for _ in range(5)])
print(make_score_keeper(2)())


def make_broken_keeper(points_per_goal):
    total = 0

    def score():
        total += points_per_goal      # assignment makes total local
        return total

    return score


try:
    make_broken_keeper(3)()
except UnboundLocalError as error:
    print("UnboundLocalError:", error)

# 2. n is looked up at call time; a default value captures it at definition time.
print([f(10) for f in [lambda x: x * n for n in range(1, 6)]])
print([f(10) for f in [lambda x, n=n: x * n for n in range(1, 6)]])


# 3. Each outer variable the function uses is kept in a cell.
def make_wrapper(left, right):
    def wrap(text):
        return left + text + right

    return wrap


wrap = make_wrapper("<", ">")
print(len(wrap.__closure__))
print([cell.cell_contents for cell in wrap.__closure__])
print(wrap.__code__.co_freevars)


def outer():
    def alone():
        return 1

    return alone


print(outer().__closure__)

# 4. global changes the module's reserve; nonlocal changes make_reserve's own.
reserve = 100


def make_reserve():
    reserve = 20

    def top_up():
        global reserve
        reserve += 3
        return reserve

    return top_up


top_up = make_reserve()
print(top_up())
print(top_up())
print(reserve)

reserve = 100


def make_reserve():
    reserve = 20

    def top_up():
        nonlocal reserve
        reserve += 3
        return reserve

    return top_up


top_up = make_reserve()
print(top_up())
print(top_up())
print(reserve)

# Output, Python 3.10.12:
# [3, 6, 9, 12, 15]
# 2
# UnboundLocalError: local variable 'total' referenced before assignment
# [50, 50, 50, 50, 50]
# [10, 20, 30, 40, 50]
# 2
# ['<', '>']
# ('left', 'right')
# None
# 103
# 106
# 106
# 23
# 26
# 100
