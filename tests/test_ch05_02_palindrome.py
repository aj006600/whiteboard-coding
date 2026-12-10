import unittest

from tests.support import load

m = load("ch05_02_palindrome")
FUNCS = ["is_palindrome_builtin", "is_palindrome_two_pointers"]


class TestPalindrome(unittest.TestCase):
    def test_palindromes(self):
        for name in FUNCS:
            for s in ["racecar", "abba", "aba", "noon", "12321"]:
                with self.subTest(func=name, s=s):
                    self.assertIs(getattr(m, name)(s), True)

    def test_not_palindromes(self):
        for name in FUNCS:
            for s in ["abc", "ab", "abca", "Aba", "race car"]:
                with self.subTest(func=name, s=s):
                    self.assertIs(getattr(m, name)(s), False)

    def test_edges(self):
        for name in FUNCS:
            for s in ["", "a", " "]:
                with self.subTest(func=name, s=s):
                    self.assertIs(getattr(m, name)(s), True)


if __name__ == "__main__":
    unittest.main()
