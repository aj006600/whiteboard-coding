import unittest

from tests.support import load

m = load("ch04_05_reverse_integer")
FUNCS = ["reverse_int_str", "reverse_int_math"]


class TestReverseInteger(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for x, want in {123: 321, 1: 1, 1234567: 7654321, 11: 11}.items():
                with self.subTest(func=name, x=x):
                    self.assertEqual(getattr(m, name)(x), want)

    def test_negative(self):
        for name in FUNCS:
            for x, want in {-123: -321, -5: -5, -120: -21}.items():
                with self.subTest(func=name, x=x):
                    self.assertEqual(getattr(m, name)(x), want)

    def test_trailing_zeros_and_zero(self):
        for name in FUNCS:
            for x, want in {120: 21, 1000: 1, 0: 0}.items():
                with self.subTest(func=name, x=x):
                    self.assertEqual(getattr(m, name)(x), want)


if __name__ == "__main__":
    unittest.main()
