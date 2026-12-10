import unittest

from tests.support import load

m = load("ch03_06_power")
FUNCS = ["power_builtin", "power_loop", "power_fast"]


class TestPower(unittest.TestCase):
    def test_normal(self):
        cases = [(2, 10, 1024), (3, 4, 81), (5, 3, 125), (2, 1, 2)]
        for name in FUNCS:
            for base, exp, want in cases:
                with self.subTest(func=name, base=base, exp=exp):
                    self.assertEqual(getattr(m, name)(base, exp), want)

    def test_edges(self):
        cases = [(3, 0, 1), (0, 0, 1), (0, 5, 0), (-2, 3, -8), (-2, 4, 16), (1, 1000, 1)]
        for name in FUNCS:
            for base, exp, want in cases:
                with self.subTest(func=name, base=base, exp=exp):
                    self.assertEqual(getattr(m, name)(base, exp), want)

    def test_big_exponent(self):
        self.assertEqual(m.power_fast(2, 100), 1267650600228229401496703205376)


if __name__ == "__main__":
    unittest.main()
