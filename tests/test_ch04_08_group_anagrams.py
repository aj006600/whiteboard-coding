import unittest

from tests.support import load

m = load("ch04_08_group_anagrams")
FUNCS = ["group_anagrams_compare", "group_anagrams_sorted", "group_anagrams_count"]


class TestGroupAnagrams(unittest.TestCase):
    def test_normal(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        want = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(words), want)

    def test_same_letters_different_counts(self):
        # 字母種類一樣但個數不同的，不能分在同一組
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(["aab", "abb", "ab", "bba"]), [["aab"], ["abb", "bba"], ["ab"]])

    def test_duplicates_and_empty_word(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(["a", "a", "", "b"]), [["a", "a"], [""], ["b"]])

    def test_empty_and_one(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([]), [])
                self.assertEqual(getattr(m, name)(["abc"]), [["abc"]])


if __name__ == "__main__":
    unittest.main()
