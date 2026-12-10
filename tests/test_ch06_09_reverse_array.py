import unittest

from tests.support import load

m = load("ch06_09_reverse_array")

CASES = [
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2, 3, 4], [4, 3, 2, 1]),
    ([7], [7]),
    ([], []),
    (["a", "b"], ["b", "a"]),
]


class TestReverseArray(unittest.TestCase):
    def test_builtin_returns_new_list(self):
        for nums, want in CASES:
            original = nums[:]
            with self.subTest(nums=original):
                self.assertEqual(m.reverse_array_builtin(nums), want)
                self.assertEqual(nums, original, "不能改到輸入")

    def test_in_place(self):
        for nums, want in CASES:
            data = nums[:]
            with self.subTest(nums=nums):
                result = m.reverse_array_in_place(data)
                self.assertIsNone(result, "原地修改的版本回傳 None")
                self.assertEqual(data, want)


if __name__ == "__main__":
    unittest.main()
