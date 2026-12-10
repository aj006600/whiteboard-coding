import unittest

from tests.support import load

m = load("ch04_04_gcd_lcm")
GCD_FUNCS = ["gcd_builtin", "gcd_loop", "gcd_euclid"]


class TestGcd(unittest.TestCase):
    def test_normal(self):
        cases = [(12, 18, 6), (18, 12, 6), (7, 5, 1), (100, 75, 25), (48, 180, 12), (9, 9, 9)]
        for name in GCD_FUNCS:
            for a, b, want in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(getattr(m, name)(a, b), want)

    def test_zero(self):
        for name in GCD_FUNCS:
            for a, b, want in [(0, 5, 5), (5, 0, 5), (0, 0, 0)]:
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(getattr(m, name)(a, b), want)

    def test_one_divides_other(self):
        for name in GCD_FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(6, 24), 6)


class TestLcm(unittest.TestCase):
    def test_normal(self):
        for a, b, want in [(4, 6, 12), (3, 5, 15), (6, 24, 24), (12, 18, 36), (7, 7, 7)]:
            with self.subTest(func="lcm", a=a, b=b):
                self.assertEqual(m.lcm(a, b), want)

    def test_zero(self):
        for a, b in [(0, 5), (5, 0)]:
            with self.subTest(func="lcm", a=a, b=b):
                self.assertEqual(m.lcm(a, b), 0)


if __name__ == "__main__":
    unittest.main()
