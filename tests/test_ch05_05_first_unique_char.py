import unittest

from tests.support import load

m = load("ch05_05_first_unique_char")
FUNCS = ["first_unique_brute", "first_unique_count"]


class TestFirstUniqueChar(unittest.TestCase):
    def test_found(self):
        cases = {"leetcode": "l", "loveleetcode": "v", "swiss": "w", "aabbc": "c", "z": "z"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_not_found(self):
        for name in FUNCS:
            for s in ["aabb", "", "aa", "abab"]:
                with self.subTest(func=name, s=s):
                    self.assertIsNone(getattr(m, name)(s))

    def test_case_sensitive(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)("aAa"), "A")


if __name__ == "__main__":
    unittest.main()
