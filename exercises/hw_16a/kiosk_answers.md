# Homework 16a, Assignment 3: doubled log lines

1. The original writes three lines:

       Lent Dune
       Returned Dune
       Returned Dune

2. getLogger returns the same logger for the same name every time. Each call to
   `kiosk_log` adds one more handler to that logger, and every handler writes
   the record, so the count grows with each call.
3. See `kiosk_fixed.py`: a handler guard, plus `propagate = False`.
4. The fix writes two lines, one per event.
