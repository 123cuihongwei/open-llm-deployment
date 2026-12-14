import unittest

from weights import estimate


class WeightTests(unittest.TestCase):
    def test_four_bit(self):
        self.assertEqual(estimate(27, 4), 13.5)

    def test_replicas(self):
        self.assertEqual(estimate(7.5, 16, 2), 30)

    def test_invalid_inputs(self):
        for args in [(0, 8), (-1, 4), (float("nan"), 4), (1, 5), (1, 4, 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate(*args)
