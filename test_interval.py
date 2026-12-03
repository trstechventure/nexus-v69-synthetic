import unittest

from interval import inclusive_range


class InclusiveRangeTests(unittest.TestCase):
    def test_descending_bounds_are_empty(self):
        self.assertEqual(inclusive_range(4, 2), [])
