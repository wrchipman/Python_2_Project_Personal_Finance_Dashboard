"""Homework 15a, Assignment 2: hierarchy, clause order, and cleanup."""

# 1. A parent clause catches every child, so OSError catches FileNotFoundError.
print(issubclass(FileNotFoundError, OSError),
      issubclass(FileNotFoundError, Exception),
      issubclass(KeyError, LookupError),
      issubclass(KeyError, ValueError))


class SeedError(Exception):
    pass


print([cls.__name__ for cls in SeedError.__mro__])
try:
    raise FileNotFoundError("seeds.txt")
except OSError as err:
    print(type(err).__name__)

# 2. Clauses are checked top to bottom and the first match wins, so a child
# listed after its parent can never run.
try:
    raise ValueError("x")
except Exception:
    print("general handler")
except ValueError:
    print("value handler")

try:
    raise ValueError("x")
except ValueError:
    print("value handler")
except Exception:
    print("general handler")

# 3. The handlers of a try statement do not cover its own else clause.
with open("notes.txt", "w") as handle:
    handle.write("5")

try:
    try:
        with open("notes.txt") as handle:
            handle.read()
    except Exception:
        print("handler ran")
    else:
        10 / 0
except ZeroDivisionError as err:
    print("escaped from else:", err)

try:
    with open("notes.txt") as handle:
        handle.read()
    10 / 0
except Exception:
    print("handler ran")


# 4. A return inside finally replaces the value that was on its way out.
def first():
    try:
        return "value"
    finally:
        print("finally ran")


print(first())


def second():
    try:
        return "value"
    finally:
        return "from finally"


print(second())

# Output, Python 3.10.12:
# True True True False
# ['SeedError', 'Exception', 'BaseException', 'object']
# FileNotFoundError
# general handler
# value handler
# escaped from else: division by zero
# handler ran
# finally ran
# value
# from finally
