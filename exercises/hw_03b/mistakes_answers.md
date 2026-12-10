1. `check_big` prints instead of returning, so every answer is None and `a` is empty.
2. `reduce` has no starting value, so the first order dictionary becomes the total and adding a number to it raises TypeError.
3. `make_at_least` returns `test()` instead of `test`, so calling the builder raises TypeError for the missing `order` argument.
