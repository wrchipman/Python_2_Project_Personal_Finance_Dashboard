"""Homework 19, Assignment 2: dates, parsing, and nan.

Values from steps 1 and 2 depend on the day the file is run.
"""
from datetime import date, datetime, timedelta

# 1. A date minus a date is a timedelta. The birthday here is an example.
today = date.today()
birthday = date(today.year, 3, 14)
if birthday <= today:
    birthday = birthday.replace(year=today.year + 1)
gap = birthday - today
print(type(gap).__name__, gap.days)

# 2.
later = datetime.now() + timedelta(days=90)
print(later.strftime("%Y-%m-%d"))
print(later.strftime("%d/%m/%Y %H:%M"))
print(later.strftime("%A, %B %d, %Y"))

# 3.
try:
    datetime.strptime("14/03/2026", "%Y-%m-%d")
except ValueError as error:
    print(error)

# 4. Month 13 and February 30 fail; a missing leading zero is accepted.
for text in ("2024-13-01", "2024-02-30", "2024-2-9"):
    try:
        parsed = datetime.strptime(text, "%Y-%m-%d")
        print(text, "->", parsed.strftime("%Y-%m-%d"))
    except ValueError as error:
        print(text, "-> ValueError:", error)

# 5. Every ordering or equality test with nan is False, so "<= 0" does not
# catch it. Requiring 0 < x <= 200 and negating that does.
nan = float("nan")
print(nan <= 0, nan > 200, nan == nan, not 0 < nan <= 200)

# Output, Python 3.10.12:
# timedelta 94
# 2027-03-10
# 10/03/2027 19:57
# Wednesday, March 10, 2027
# time data '14/03/2026' does not match format '%Y-%m-%d'
# 2024-13-01 -> ValueError: time data '2024-13-01' does not match format '%Y-%m-%d'
# 2024-02-30 -> ValueError: day is out of range for month
# 2024-2-9 -> 2024-02-09
# False False False True
