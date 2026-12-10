"""Homework 16a, Assignment 2, step 2: two named loggers."""
import logging
import sys

for name, level in (("app.module_a", logging.DEBUG),
                    ("app.module_b", logging.ERROR)):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)
    handler.setFormatter(logging.Formatter(
        f"handler of {name}: %(levelname)s %(message)s"))
    logger.addHandler(handler)

logging.getLogger("app.module_a").warning("only module_a shows this")

# Output, Python 3.10.12:
# handler of app.module_a: WARNING only module_a shows this
