"""Homework 2a, Assignment 4: fixed signatures."""


def record_visit(name, visits=None):
    if visits is None:
        visits = []
    visits.append(name)
    return visits


def book_tour(visitors, guide="Sam", *, group=False):
    ...


def make_badge(name, size="M"):
    return f"{name} {size}"


print(record_visit("Ana"), record_visit("Ben"))
print(make_badge("Ana", size="L"))
try:
    make_badge("Ana", sise="L")
except TypeError as error:
    print("TypeError:", error)

# Output, Python 3.10.12:
# ['Ana'] ['Ben']
# Ana L
# TypeError: make_badge() got an unexpected keyword argument 'sise'
