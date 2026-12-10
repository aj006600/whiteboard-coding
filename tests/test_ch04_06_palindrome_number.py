import unittest

from tests.support import load

m = load("ch04_06_palindrome_number")
FUNCS = ["is_palindrome_num_str", "is_palindrome_num_math"]


class TestPalindromeNumber(unittest.TestCase):
    def test_palindromes(self):
        for name in FUNCS:
            for x in [121, 1221, 7, 0, 12321, 1001]:
                with self.subTest(func=name, x=x):
                    self.assertTrue(getattr(m, name)(x))

    def test_not_palindromes(self):
        for name in FUNCS:
            for x in [123, 10, 100, 1231, 12]:
                with self.subTest(func=name, x=x):
                    self.assertFalse(getattr(m, name)(x))

    def test_negative(self):
        for name in FUNCS:
            for x in [-121, -1, -11]:
                with self.subTest(func=name, x=x):
                    self.assertFalse(getattr(m, name)(x))


if __name__ == "__main__":
    unittest.main()
