"""Homework 15b, Assignment 2: chaining and context managers."""
from contextlib import contextmanager


# 1. __cause__ is set only by "from"; __context__ is set automatically.
def convert(label):
    try:
        int("x")
    except ValueError as err:
        if label == "plain":
            raise KeyError("k")
        if label == "from err":
            raise KeyError("k") from err
        raise KeyError("k") from None


for label in ("plain", "from err", "from None"):
    try:
        convert(label)
    except KeyError as e:
        print(label, "->", type(e.__cause__).__name__,
              type(e.__context__).__name__, e.__suppress_context__)


# 2. A bare raise keeps the original object; a new one has no filename.
def keeps():
    try:
        open("missing.txt")
    except FileNotFoundError:
        print("noted")
        raise


def replaces():
    try:
        open("missing.txt")
    except FileNotFoundError:
        print("noted")
        raise FileNotFoundError("again")


for func in (keeps, replaces):
    try:
        func()
    except FileNotFoundError as err:
        print(err.filename)


# 3. An exception is raised at the yield, so unguarded cleanup is skipped.
# On success the yield simply returns, which is why it looks fine.
@contextmanager
def unguarded():
    print("open")
    yield
    print("closed")


@contextmanager
def guarded():
    print("open")
    try:
        yield
    finally:
        print("closed")


for manager in (unguarded, guarded):
    try:
        with manager():
            raise ValueError
    except ValueError:
        pass


# 4. Without the bare raise the failure is swallowed and nobody finds out.
@contextmanager
def keep_list(items, reraise=True):
    saved = items.copy()
    try:
        yield items
    except Exception:
        items[:] = saved
        if reraise:
            raise


for reraise in (True, False):
    data = ["a"]
    try:
        with keep_list(data, reraise):
            data.append("x")
            raise RuntimeError("failed")
    except RuntimeError:
        print("error reached the outside")
    print(data)

# Output, Python 3.10.12:
# plain -> NoneType ValueError False
# from err -> ValueError ValueError True
# from None -> NoneType ValueError True
# noted
# missing.txt
# noted
# None
# open
# open
# closed
# error reached the outside
# ['a']
# ['a']
