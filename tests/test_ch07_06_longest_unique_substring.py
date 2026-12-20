import unittest

from tests.support import load

m = load("ch07_06_longest_unique_substring")
FUNCS = ["longest_unique_brute", "longest_unique_set", "longest_unique_dict"]


class TestLongestUniqueSubstring(unittest.TestCase):
    def test_examples(self):
        cases = [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("abcdef", 6), ("au", 2), ("aab", 2)]
        for name in FUNCS:
            for s, want in cases:
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_left_must_not_move_back(self):
        # 重複字元的上一次出現在視窗左邊之外時，left 不能往回跳
        for name in FUNCS:
            for s, want in (("abba", 2), ("tmmzuxt", 5), ("dvdf", 3)):
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_empty_and_spaces(self):
        for name in FUNCS:
            for s, want in (("", 0), (" ", 1), ("a b", 3), ("Aa", 2)):
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
