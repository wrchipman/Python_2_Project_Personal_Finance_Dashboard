# Homework 15b, Assignment 4: note

- `open_sheet` had no try around its yield, so a failed reservation never closed
  the sheet. `try/finally` in the manager covers every caller.
- `parse_spots` raised a new error without `from err`, so `__cause__` was empty.
  The translation happens here, so this is where the link belongs.
