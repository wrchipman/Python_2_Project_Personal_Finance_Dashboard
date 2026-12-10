"""Homework 16a, Assignment 2, step 1: basicConfig after a log call."""
import logging

# The first module-level call configures the root logger by itself, so the
# later basicConfig does nothing and the debug message is dropped.
logging.warning("test message")
logging.basicConfig(level=logging.DEBUG)
logging.debug("debug message")

# Output, Python 3.10.12:
# WARNING:root:test message
