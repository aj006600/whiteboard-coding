import unittest

from tests.support import load

m = load("ch04_01_reverse_string")
FUNCS = ["reverse_builtin", "reverse_loop", "reverse_two_pointers"]


class TestReverseString(unittest.TestCase):
    def test_normal(self):
        cases = {"hello": "olleh", "ab": "ba", "abc": "cba", "Hello, World!": "!dlroW ,olleH"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": "", "a": "a", "aa": "aa", " a ": " a ", "中文字": "字文中"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)



ARRAY_CASES = [
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2, 3, 4], [4, 3, 2, 1]),
    ([7], [7]),
    ([], []),
    (["a", "b"], ["b", "a"]),
]


class TestReverseArray(unittest.TestCase):
    def test_builtin_returns_new_list(self):
        for nums, want in ARRAY_CASES:
            original = nums[:]
            with self.subTest(nums=original):
                self.assertEqual(m.reverse_builtin(nums), want)
                self.assertEqual(nums, original, "不能改到輸入")

    def test_in_place(self):
        for nums, want in ARRAY_CASES:
            data = nums[:]
            with self.subTest(nums=nums):
                result = m.reverse_array_in_place(data)
                self.assertIsNone(result, "原地修改的版本回傳 None")
                self.assertEqual(data, want)


if __name__ == "__main__":
    unittest.main()
