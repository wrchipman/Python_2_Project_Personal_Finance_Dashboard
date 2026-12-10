# Homework 16b, Assignment 2: reading the debug session

1. Line 7, `days = late_days(due_day, returned_day)`. It has not run yet.
2. It stepped into `late_days`; `--Call--` shows it.
3. `> fines.py(2)late_days()->-2`. The value was -2.
4. Days late should never go below zero: change line 2 to
   `return max(0, returned_day - due_day)`.
5. The fixed script prints 0.
