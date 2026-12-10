"""Homework 20a, Assignment 4: tests for the Pantry class."""
import unittest

from pantry.stock import Pantry


class TestPantry(unittest.TestCase):

    def setUp(self):
        self.pantry = Pantry()

    def test_new_pantry_reports_zero_for_rice(self):
        self.assertEqual(self.pantry.count_of("rice"), 0)

    def test_add_stores_the_count(self):
        self.pantry.add("rice", 3)
        self.assertEqual(self.pantry.count_of("rice"), 3)

    def test_adding_same_item_twice_sums_the_counts(self):
        self.pantry.add("rice", 3)
        self.pantry.add("rice", 2)
        self.assertEqual(self.pantry.count_of("rice"), 5)

    def test_add_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.pantry.add("rice", 0)

    def test_remove_more_than_stocked_raises_value_error(self):
        self.pantry.add("rice", 1)
        with self.assertRaises(ValueError):
            self.pantry.remove("rice", 2)

# Output of python -m unittest discover -s tests -p "test_*.py" -v
# (run from pantry_practice, Python 3.10.12). Not checked with flake8.
# test_add_stores_the_count (test_stock.TestPantry) ... ok
# test_add_zero_raises_value_error (test_stock.TestPantry) ... ok
# test_adding_same_item_twice_sums_the_counts (test_stock.TestPantry) ... ok
# test_new_pantry_reports_zero_for_rice (test_stock.TestPantry) ... ok
# test_remove_more_than_stocked_raises_value_error (test_stock.TestPantry) ... ok
#
# ----------------------------------------------------------------------
# Ran 5 tests in 0.001s
#
# OK
