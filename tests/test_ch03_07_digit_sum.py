import unittest

from tests.support import load

m = load("ch03_07_digit_sum")
FUNCS = ["digit_sum_str", "digit_sum_loop", "digit_sum_recursive"]


class TestDigitSum(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for n, want in {1234: 10, 99: 18, 1000: 1, 7: 7}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_edges(self):
        for name in FUNCS:
            for n, want in {0: 0, -507: 12, -9: 9}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)


if __name__ == "__main__":
    unittest.main()
