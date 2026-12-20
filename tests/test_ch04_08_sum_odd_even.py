import unittest

from tests.support import load

m = load("ch04_08_sum_odd_even")
SUM_FUNCS = ["sum_loop", "sum_recursive", "sum_formula"]
PAIR_FUNCS = ["odd_even_sums_loop", "odd_even_sums_formula"]


class TestSum(unittest.TestCase):
    def test_values(self):
        for name in SUM_FUNCS:
            for n, want in {0: 0, 1: 1, 4: 10, 10: 55, 100: 5050}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_returns_int(self):
        with self.subTest(func="sum_formula"):
            self.assertIsInstance(m.sum_formula(10), int)


class TestOddEvenSums(unittest.TestCase):
    def test_even_n(self):
        for name in PAIR_FUNCS:
            for n, want in {10: (25, 30), 4: (4, 6), 2: (1, 2), 100: (2500, 2550)}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_odd_n(self):
        for name in PAIR_FUNCS:
            for n, want in {5: (9, 6), 1: (1, 0), 7: (16, 12)}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_zero(self):
        for name in PAIR_FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(0), (0, 0))


if __name__ == "__main__":
    unittest.main()
