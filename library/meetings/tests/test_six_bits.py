"""Finite checks for the six-bit exercise."""
from collections import Counter
import unittest

from examples.six_bits import WORDS, mismatch, orbits, product, reverse, rotate


class SixBitsTests(unittest.TestCase):
    def test_orbits(self):
        rotations = list(orbits(rotate))
        self.assertEqual(Counter(map(len, rotations)), {1: 2, 2: 1, 3: 2, 6: 9})
        self.assertEqual(set.union(*rotations), set(WORDS))
        other = list(orbits(reverse, lambda x: 63 ^ x, lambda x: rotate(rotate(rotate(x)))))
        self.assertEqual(len(other), len(rotations))
        self.assertIn({0, 63}, other)
        self.assertNotIn({0, 63}, rotations)
        self.assertEqual(len(list(orbits(rotate, reverse, lambda x: 63 ^ x))), 8)

    def test_field(self):
        for x in WORDS:
            self.assertEqual(product(x, 1), x)
            if x:
                self.assertEqual({product(x, y) for y in WORDS}, set(WORDS))

    def test_coordinate_changes(self):
        self.assertEqual(mismatch(reverse), (1, 1, 32, 48))
        self.assertIsNone(mismatch(lambda x: product(x, x)))
        self.assertEqual({product(x, x) for x in WORDS}, set(WORDS))
        for x in WORDS:
            for y in WORDS:
                self.assertEqual(reverse(x ^ y), reverse(x) ^ reverse(y))
                self.assertEqual(product(x ^ y, x ^ y), product(x, x) ^ product(y, y))
                transported = reverse(product(reverse(x), reverse(y)))
                self.assertEqual(reverse(transported), product(reverse(x), reverse(y)))


if __name__ == "__main__":
    unittest.main()
