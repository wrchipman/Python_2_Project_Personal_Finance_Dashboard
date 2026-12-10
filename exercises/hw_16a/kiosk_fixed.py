"""Homework 16a, Assignment 3: the doubled log lines, fixed."""
import logging


def kiosk_log():
    log = logging.getLogger("kiosk")
    if not log.handlers:
        log.setLevel(logging.INFO)
        log.addHandler(logging.FileHandler("kiosk.log"))
        log.propagate = False
    return log


def lend(title):
    kiosk_log().info("Lent %s", title)


def take_back(title):
    kiosk_log().info("Returned %s", title)


lend("Dune")
take_back("Dune")
with open("kiosk.log") as handle:
    print(handle.read(), end="")

# Output, Python 3.10.12:
# Lent Dune
# Returned Dune
