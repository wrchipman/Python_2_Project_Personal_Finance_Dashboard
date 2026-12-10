"""Homework 12a, Assignment 2: override and super() behavior."""


class A:
    def greet(self):
        print("hello from A")


class B(A):
    def greet(self):
        print("hello from B")


class C(B):
    pass


# 1. The search stops at the first match, which is B.
C().greet()


# 2. super() runs A's version first, then B's own print.
def greet(self):
    super(B, self).greet()  # same as super().greet() written inside the class
    print("hello from B")


B.greet = greet
C().greet()

# 3. With no greet on B, the search moves on to A.
del B.greet
C().greet()

# Output, Python 3.10.12:
# hello from B
# hello from A
# hello from B
# hello from A
