"""Homework 21a, Assignment 4: three views of one profile.

First create inventory.prof in this folder:
    python -m cProfile -o inventory.prof inventory_report.py
"""
import pstats

stats = pstats.Stats("inventory.prof")
stats.sort_stats("tottime").print_stats(3)
stats.sort_stats("ncalls").print_stats(3)
stats.sort_stats("cumulative").print_stats("inventory_report.py", 3)
