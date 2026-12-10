import unittest

from tests.support import load

m = load("ch00_02_factorial")
FUNCS = ["factorial_recursive", "factorial_loop"]


class TestFactorial(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for n, want in {3: 6, 4: 24, 5: 120, 10: 3628800}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_edges(self):
        for name in FUNCS:
            for n, want in {0: 1, 1: 1}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)


if __name__ == "__main__":
    unittest.main()
