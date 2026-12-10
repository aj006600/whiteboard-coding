import unittest

from tests.support import load

m = load("ch06_07_move_zeros")

CASES = [
    ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
    ([1, 2, 3], [1, 2, 3]),
    ([0, 0], [0, 0]),
    ([0], [0]),
    ([], []),
    ([4, 0, 0, -2, 0, 5], [4, -2, 5, 0, 0, 0]),
    ([1, 0], [1, 0]),
]


class TestMoveZeros(unittest.TestCase):
    def test_new_list(self):
        for nums, want in CASES:
            original = nums[:]
            with self.subTest(nums=original):
                self.assertEqual(m.move_zeros_new_list(nums), want)
                self.assertEqual(nums, original, "不能改到輸入")

    def test_in_place(self):
        for nums, want in CASES:
            data = nums[:]
            with self.subTest(nums=nums):
                result = m.move_zeros_in_place(data)
                self.assertIsNone(result, "原地修改的版本回傳 None")
                self.assertEqual(data, want)


if __name__ == "__main__":
    unittest.main()
