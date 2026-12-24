import unittest

from tests.support import load

m = load("ch03_05_reverse_integer")
FUNCS = ["reverse_int_str", "reverse_int_math"]
PALINDROME = ["is_palindrome_num_str", "is_palindrome_num_math"]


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


class TestPalindromeNumber(unittest.TestCase):
    def test_palindromes(self):
        for name in PALINDROME:
            for x in [121, 1221, 7, 0, 12321, 1001]:
                with self.subTest(func=name, x=x):
                    self.assertTrue(getattr(m, name)(x))

    def test_not_palindromes(self):
        for name in PALINDROME:
            for x in [123, 10, 100, 1231, 12]:
                with self.subTest(func=name, x=x):
                    self.assertFalse(getattr(m, name)(x))

    def test_negative(self):
        for name in PALINDROME:
            for x in [-121, -1, -11]:
                with self.subTest(func=name, x=x):
                    self.assertFalse(getattr(m, name)(x))


if __name__ == "__main__":
    unittest.main()
