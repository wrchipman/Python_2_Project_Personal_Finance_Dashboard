# Homework 6, Assignment 4: circular import

Original files are in `circular_original/`, the fix is in `circular_fixed/`.

## Error from the original (Python 3.10.12)

```
Traceback (most recent call last):
  File "exercises/hw_06/circular_original/library.py", line 2, in <module>
    import members
  File "exercises/hw_06/circular_original/members.py", line 2, in <module>
    from loans import count_loans
  File "exercises/hw_06/circular_original/loans.py", line 2, in <module>
    from members import MAX_LOANS
ImportError: cannot import name 'MAX_LOANS' from partially initialized module 'members' (most likely due to a circular import) (exercises/hw_06/circular_original/members.py)
```

## Answers

- The cycle is `from loans import count_loans` in members.py and
  `from members import MAX_LOANS` in loans.py.
- loans.py asked members for MAX_LOANS while members was only partly loaded.
  The `MAX_LOANS = 3` line had not run yet.
- Fix: move the shared constant to limits.py, which imports nothing, and have
  both modules import it from there. library.py is unchanged.
