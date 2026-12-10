"""Benchmark: linear list membership vs. set membership for category lookups.

Mirrors the real pattern in Dashboard._is_income_category(), which
currently does a linear scan through self._categories. This benchmark
isolates just the membership-check cost at realistic scale to show
why a set-backed lookup would be the correct fix if category volume
ever grew large enough to matter.
"""

import timeit

SETUP = """
import random
category_list = [f"Category-{i}" for i in range(1500)]
category_set = set(category_list)
lookup_names = [f"Category-{random.randint(0, 1499)}" for _ in range(200)]
"""

LIST_LOOKUP = """
for name in lookup_names:
    found = name in category_list
"""

SET_LOOKUP = """
for name in lookup_names:
    found = name in category_set
"""

NUMBER = 10000


def main() -> None:
    """Run both benchmarks and print a formatted comparison."""
    list_total = timeit.timeit(LIST_LOOKUP, setup=SETUP, number=NUMBER)
    set_total = timeit.timeit(SET_LOOKUP, setup=SETUP, number=NUMBER)

    list_per_call = list_total / NUMBER
    set_per_call = set_total / NUMBER
    speedup = list_per_call / set_per_call

    print(f"List membership (O(n)): {list_per_call * 1_000_000:.3f} µs/call")
    print(f"Set membership  (O(1)): {set_per_call * 1_000_000:.3f} µs/call")
    print(f"Speedup: {speedup:.1f}x faster with a set")


if __name__ == "__main__":
    main()