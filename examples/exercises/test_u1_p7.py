"""Tests for u1_p7.py: do not edit. Run: python3 -m unittest test_u1_p7 -v"""
import unittest

from u1_p7 import rotate


class RotateTest(unittest.TestCase):
    def test_moves_the_first_k_items_to_the_end(self):
        self.assertEqual(rotate([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2])

    def test_rotating_by_zero_gives_the_same_items(self):
        self.assertEqual(rotate(['a', 'b', 'c'], 0), ['a', 'b', 'c'])

    def test_k_larger_than_the_list_wraps_around(self):
        self.assertEqual(rotate([1, 2, 3], 4), [2, 3, 1])

    def test_k_equal_to_the_length_gives_the_same_items(self):
        self.assertEqual(rotate([1, 2, 3], 3), [1, 2, 3])

    def test_empty_list_gives_empty_list(self):
        self.assertEqual(rotate([], 3), [])

    def test_returns_a_new_list_and_leaves_the_argument_unchanged(self):
        items = [1, 2, 3]
        result = rotate(items, 1)
        self.assertEqual(items, [1, 2, 3])
        self.assertIsNot(result, items)


if __name__ == '__main__':
    unittest.main()
