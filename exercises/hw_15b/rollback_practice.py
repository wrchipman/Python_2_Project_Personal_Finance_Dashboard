"""Homework 15b, Assignment 3: rollback manager for a shopping list."""
from contextlib import contextmanager


@contextmanager
def keep_items(items):
    saved = items.copy()
    try:
        yield items
    except Exception:
        items[:] = saved
        raise


if __name__ == "__main__":
    items = ["milk", "eggs"]
    try:
        with keep_items(items) as working:
            working.append("bread")
            raise ValueError("out of stock")
    except ValueError as err:
        print(err)
        print(items)

    with keep_items(items) as working:
        working.append("bread")
    print(items)

# Output, Python 3.10.12:
# out of stock
# ['milk', 'eggs']
# ['milk', 'eggs', 'bread']
