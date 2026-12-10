import unittest

from tests.support import load

m = load("ch05_04_anagram")
FUNCS = ["is_anagram_sorted", "is_anagram_count"]


class TestAnagram(unittest.TestCase):
    def test_true(self):
        cases = [("listen", "silent"), ("anagram", "nagaram"), ("abc", "cba"), ("", ""), ("a", "a")]
        for name in FUNCS:
            for a, b in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertIs(getattr(m, name)(a, b), True)

    def test_false(self):
        cases = [("rat", "car"), ("aab", "abb"), ("a", "ab"), ("ab", "a"), ("Listen", "silent"), ("a", "")]
        for name in FUNCS:
            for a, b in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertIs(getattr(m, name)(a, b), False)


if __name__ == "__main__":
    unittest.main()
