import unittest

from tests.support import load

m = load("ch00_01_sum_to_n")
FUNCS = ["sum_loop", "sum_recursive"]


class TestSumToN(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for n, want in {4: 10, 10: 55, 100: 5050}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_edges(self):
        for name in FUNCS:
            for n, want in {0: 0, 1: 1}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)


if __name__ == "__main__":
    unittest.main()
