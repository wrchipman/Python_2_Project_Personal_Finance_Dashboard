"""Homework 1b, Assignment 3 Part A: predict, then run."""

print("2026-10-31".isdigit(), "2026".isdigit())    # hyphens are not digits
print("feature/x".startswith("feature/"), "feature/x".endswith(".py"))
print("banana".count("an"))                        # non-overlapping matches
print("banana".find("na"), "banana".find("z"))     # index of first match, or -1

# Output, Python 3.10.12:
# False True
# True False
# 2
# 2 -1
