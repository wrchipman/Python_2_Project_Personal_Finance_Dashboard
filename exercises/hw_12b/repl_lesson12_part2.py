"""Homework 12b, Assignment 2: MRO and isinstance behavior."""


class A:
    def greet(self):
        print("A is running")


class B(A):
    def greet(self):
        print("B is running")


class C(B):
    pass


# 1. B is the first class in the order that has greet.
print([cls.__name__ for cls in C.__mro__])
C().greet()


# 2. B calls up to A first, then prints its own line.
class B(A):
    def greet(self):
        super().greet()
        print("B is running")


class C(B):
    pass


C().greet()

# 3. isinstance and issubclass follow the chain upward only, so C is a
# subclass of A but A is not a subclass of C.
c = C()
print(isinstance(c, A), isinstance(c, B), isinstance(c, C))
print(issubclass(C, A), issubclass(A, C))

# Output, Python 3.10.12:
# ['C', 'B', 'A', 'object']
# B is running
# A is running
# B is running
# True True True
# True False
