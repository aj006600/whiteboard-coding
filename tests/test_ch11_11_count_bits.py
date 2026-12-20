import unittest

from tests.support import load

m = load("ch11_11_count_bits")
WEIGHT = ["hamming_weight_bin", "hamming_weight"]
COUNT = ["count_bits_each", "count_bits"]


class TestHammingWeight(unittest.TestCase):
    def test_values(self):
        cases = {0: 0, 1: 1, 2: 1, 11: 3, 128: 1, 255: 8, 2 ** 31 - 1: 31, 0xFFFFFFFD: 31}
        for name in WEIGHT:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)


class TestCountBits(unittest.TestCase):
    def test_values(self):
        cases = {
            0: [0],
            2: [0, 1, 1],
            5: [0, 1, 1, 2, 1, 2],
            16: [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1],
        }
        for name in COUNT:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_matches_bin(self):
        for name in COUNT:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(300), [bin(i).count("1") for i in range(301)])


if __name__ == "__main__":
    unittest.main()
