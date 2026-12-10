1. `get_city()` calls the function instead of passing it, so the line raises TypeError for the missing `trip` argument.
2. `count_days` prints instead of returning, so `counts` becomes `[None, None]`.
3. `add_flag` changes the dictionary it receives, so the original `trips` gain a "long" key.
