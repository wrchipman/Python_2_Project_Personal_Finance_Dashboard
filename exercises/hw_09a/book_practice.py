"""Homework 9a, Assignment 3: Book class."""


class Book:
    def __init__(self, title, author, pages=100):
        self.title = title
        self.author = author
        self.pages = pages
        self.bookmark = 0

    def read(self, pages_read):
        if pages_read <= 0:
            return False
        self.bookmark = min(self.bookmark + pages_read, self.pages)
        return True

    def percent_done(self):
        return round(self.bookmark / self.pages * 100, 1)

    def __str__(self):
        return f"{self.title} by {self.author}, page {self.bookmark} of {self.pages}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.pages})"


book = Book("Dune", "Frank Herbert", 412)
other = Book("Emma", "Jane Austen")
print(book)
print(repr(book))
print(book.read(100), book.percent_done())
print(book.read(-5), book.bookmark)
print(book.read(400), book.percent_done())
print(book)
print(other)

# Output, Python 3.10.12:
# Dune by Frank Herbert, page 0 of 412
# Book('Dune', 'Frank Herbert', 412)
# True 24.3
# False 100
# True 100.0
# Dune by Frank Herbert, page 412 of 412
# Emma by Jane Austen, page 0 of 100
