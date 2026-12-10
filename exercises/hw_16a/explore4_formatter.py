"""Homework 16a, Assignment 2, step 4: formatters."""
import logging
import sys

logger = logging.getLogger("demo")
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler(sys.stdout)
logger.addHandler(handler)

handler.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(message)s"))
logger.warning("test message")
handler.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s %(message)s"))
logger.warning("test message")

# Output, Python 3.10.12:
# 2026-12-10 19:57:26,149 WARNING test message
# 2026-12-10 19:57:26,149 WARNING demo test message
