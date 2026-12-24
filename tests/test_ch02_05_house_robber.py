import unittest

from tests.support import load

m = load("ch02_05_house_robber")
FUNCS = ["rob_recursive", "rob_memo", "rob_list", "rob_two_vars"]


class TestHouseRobber(unittest.TestCase):
    def test_examples(self):
        cases = [
            ([1, 2, 3, 1], 4),
            ([2, 7, 9, 3, 1], 12),
            ([2, 1, 1, 2], 4),
            ([5, 1, 1, 5], 10),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_small(self):
        for name in FUNCS:
            for nums, want in [([], 0), ([5], 5), ([2, 9], 9), ([0, 0, 0], 0)]:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_matches_brute_force(self):
        # 窮舉所有「沒有相鄰」的選法，跟每個寫法比對
        nums = [(i * 7) % 11 for i in range(14)]
        n = len(nums)
        want = max(
            sum(nums[i] for i in range(n) if mask >> i & 1)
            for mask in range(1 << n)
            if mask & (mask >> 1) == 0
        )
        for name in FUNCS:
            with self.subTest(func=name, n=n):
                self.assertEqual(getattr(m, name)(nums), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            nums = [2, 7, 9, 3, 1]
            getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertEqual(nums, [2, 7, 9, 3, 1])


if __name__ == "__main__":
    unittest.main()
