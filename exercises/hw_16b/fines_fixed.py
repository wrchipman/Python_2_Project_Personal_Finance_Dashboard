"""Homework 16b, Assignment 2: the fines script, fixed."""


def late_days(due_day, returned_day):
    return max(0, returned_day - due_day)


def fine_for(due_day, returned_day, daily_fine):
    days = late_days(due_day, returned_day)
    fine = days * daily_fine
    return fine


print(fine_for(10, 8, 25))

# Output, Python 3.10.12:
# 0
