"""Homework 13a, Assignment 3: library checkout desk."""
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def describe(self): ...

    @abstractmethod
    def loan_days(self): ...

    def due_message(self):
        return f"{self.describe()}, due in {self.loan_days()} days"


class Book(LibraryItem):
    def describe(self):
        return f"Book: {self.title}"

    def loan_days(self):
        return 21


class Dvd(LibraryItem):
    def describe(self):
        return f"DVD: {self.title}"

    def loan_days(self):
        return 7


class Magazine:
    def __init__(self, title):
        self.title = title

    def due_message(self):
        return f"Magazine: {self.title}, due in 3 days"


def print_due_messages(items):
    for item in items:
        print(item.due_message())


print_due_messages([Book("Dune"), Dvd("Alien"), Magazine("Wired")])

try:
    LibraryItem("x")
except TypeError as error:
    print(error)


class Audio(LibraryItem):
    # Defining an incomplete child is allowed and prints nothing by itself.
    # This line is what shows a message at definition time.
    print("Audio class defined")

    def describe(self):
        return f"Audio: {self.title}"


try:
    Audio("x")
except TypeError as error:
    print(error)

# Output, Python 3.10.12:
# Book: Dune, due in 21 days
# DVD: Alien, due in 7 days
# Magazine: Wired, due in 3 days
# Can't instantiate abstract class LibraryItem with abstract methods describe, loan_days
# Audio class defined
# Can't instantiate abstract class Audio with abstract method loan_days
