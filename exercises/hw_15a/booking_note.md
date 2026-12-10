# Homework 15a, Assignment 4: note

- `reserve` caught the error it had just raised and returned False, hiding the
  failure. Removing the try lets the caller, which can report it, handle it.
- `book` listed `except Exception` first, so the BookingError clause could never
  run. The narrower clause goes first.
