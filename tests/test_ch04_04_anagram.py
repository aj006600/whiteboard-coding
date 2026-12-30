import unittest

from tests.support import load

m = load("ch04_04_anagram")
FUNCS = ["is_anagram_sorted", "is_anagram_count"]
GROUP = ["group_anagrams_sorted"]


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


class TestGroupAnagrams(unittest.TestCase):
    def test_normal(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        want = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
        for name in GROUP:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(words), want)

    def test_same_letters_different_counts(self):
        # 字母種類一樣但個數不同的，不能分在同一組
        for name in GROUP:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(["aab", "abb", "ab", "bba"]), [["aab"], ["abb", "bba"], ["ab"]])

    def test_duplicates_and_empty_word(self):
        for name in GROUP:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(["a", "a", "", "b"]), [["a", "a"], [""], ["b"]])

    def test_empty_and_one(self):
        for name in GROUP:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([]), [])
                self.assertEqual(getattr(m, name)(["abc"]), [["abc"]])


if __name__ == "__main__":
    unittest.main()
