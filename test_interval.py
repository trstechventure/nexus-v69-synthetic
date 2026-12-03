import unittest

from interval import inclusive_range


class InclusiveRangeTests(unittest.TestCase):
    def test_equal_bounds_include_endpoint(self):
        self.assertEqual(inclusive_range(3, 3), [3])

    def test_ascending_bounds_include_endpoint(self):
        self.assertEqual(inclusive_range(1, 3), [1, 2, 3])

    def test_descending_bounds_are_empty(self):
        self.assertEqual(inclusive_range(4, 2), [])
