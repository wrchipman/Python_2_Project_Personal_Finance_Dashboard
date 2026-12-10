import logging


def kiosk_log():
    log = logging.getLogger("kiosk")
    log.setLevel(logging.INFO)
    log.addHandler(logging.FileHandler("kiosk.log"))
    return log


def lend(title):
    log = kiosk_log()
    log.info("Lent %s", title)


def take_back(title):
    log = kiosk_log()
    log.info("Returned %s", title)
