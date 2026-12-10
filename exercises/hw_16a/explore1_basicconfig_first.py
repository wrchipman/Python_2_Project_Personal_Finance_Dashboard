"""Homework 16a, Assignment 2, step 1: basicConfig first."""
import logging

# The root logger has no handler yet, so basicConfig sets it to DEBUG.
logging.basicConfig(level=logging.DEBUG)
logging.debug("debug message")

# Output, Python 3.10.12:
# DEBUG:root:debug message
