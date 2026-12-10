"""Homework 16a, Assignment 2, step 3: the handler guard."""
import logging

first = logging.getLogger("demo")
first.addHandler(logging.StreamHandler())
again = logging.getLogger("demo")
print(first is again, len(again.handlers))


def setup():
    logger = logging.getLogger("guarded")
    if not logger.handlers:
        logger.addHandler(logging.StreamHandler())
    return logger


setup()
print(len(setup().handlers))

# Output, Python 3.10.12:
# True 1
# 1
