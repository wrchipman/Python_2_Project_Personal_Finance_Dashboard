"""Homework 21a, Assignment 2: a hand-written loop against sum()."""
import timeit

step_counts = list(range(50000))
RUNS = 200


def total_loop(values):
    total = 0
    for value in values:
        total += value
    return total


def total_builtin(values):
    return sum(values)


assert total_loop(step_counts) == total_builtin(step_counts)

loop = timeit.timeit(lambda: total_loop(step_counts), number=RUNS) / RUNS
builtin = timeit.timeit(lambda: total_builtin(step_counts), number=RUNS) / RUNS
print(f"loop:    {loop:.6f} s per run")
print(f"builtin: {builtin:.6f} s per run")
print(f"loop is {loop / builtin:.1f}x slower than builtin")

# Output, Python 3.10.12:
# loop:    0.002060 s per run
# builtin: 0.000249 s per run
# loop is 8.3x slower than builtin
