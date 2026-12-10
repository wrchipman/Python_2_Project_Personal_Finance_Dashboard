"""Homework 2b, Assignment 2: hints, docstrings, and help()."""


def water_plant(name: str, ml: int = 250, *, mist: bool = False) -> str:
    return f"{name}: {ml} ml, mist={mist}"


print(water_plant.__annotations__)
# No error: Python stores hints and never checks them, and an f-string accepts any value.
print(water_plant("fern", "lots"))


def water_plant(name: str, ml: int = 250, *, mist: bool = False) -> str:
    """Describe one watering.

    Args:
        name: The plant being watered.
        ml: Amount of water in millilitres.
        mist: Whether the leaves are misted too.

    Returns:
        A short description of the watering.
    """
    return f"{name}: {ml} ml, mist={mist}"


print(water_plant.__doc__)
help(water_plant)


def moved(name):
    result = name
    """No longer the first statement, so this is not a docstring."""
    return result


print(moved.__doc__)


def show(*words, **options):
    print(words, options)


show("a", "b", loud=True)
show(*["a", "b"], **{"loud": True})

# Output, Python 3.10.12:
# {'name': <class 'str'>, 'ml': <class 'int'>, 'mist': <class 'bool'>, 'return': <class 'str'>}
# fern: lots ml, mist=False
# Describe one watering.
#
#     Args:
#         name: The plant being watered.
#         ml: Amount of water in millilitres.
#         mist: Whether the leaves are misted too.
#
#     Returns:
#         A short description of the watering.
#
# Help on function water_plant in module __main__:
#
# water_plant(name: str, ml: int = 250, *, mist: bool = False) -> str
#     Describe one watering.
#
#     Args:
#         name: The plant being watered.
#         ml: Amount of water in millilitres.
#         mist: Whether the leaves are misted too.
#
#     Returns:
#         A short description of the watering.
#
# None
# ('a', 'b') {'loud': True}
# ('a', 'b') {'loud': True}
