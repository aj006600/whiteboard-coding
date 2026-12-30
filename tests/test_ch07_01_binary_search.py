import unittest

from tests.support import load

m = load("ch07_01_binary_search")
FUNCS = ["binary_search_loop"]
LINEAR = ["linear_search_loop"]
NUMS = [1, 3, 5, 7, 9, 11]


class TestBinarySearch(unittest.TestCase):
    def check(self, cases):
        for name in FUNCS:
            for nums, target, want in cases:
                with self.subTest(func=name, nums=nums, target=target):
                    self.assertEqual(getattr(m, name)(nums, target), want)

    def test_every_element(self):
        self.check([(NUMS, x, i) for i, x in enumerate(NUMS)])

    def test_not_found(self):
        # 比全部小、夾在中間、比全部大
        self.check([(NUMS, 0, -1), (NUMS, 4, -1), (NUMS, 10, -1), (NUMS, 12, -1)])

    def test_empty_single_two(self):
        self.check([
            ([], 1, -1),
            ([5], 5, 0),
            ([5], 3, -1),
            ([5], 8, -1),
            ([2, 4], 2, 0),
            ([2, 4], 4, 1),
            ([2, 4], 3, -1),
        ])

    def test_long_list(self):
        nums = list(range(0, 1000, 2))
        for name in FUNCS:
            with self.subTest(func=name):
                f = getattr(m, name)
                self.assertTrue(all(f(nums, x) == x // 2 for x in nums))
                self.assertTrue(all(f(nums, x) == -1 for x in range(-1, 1001, 2)))

    def test_negative_numbers(self):
        self.check([([-9, -4, 0, 3], -4, 1), ([-9, -4, 0, 3], -5, -1)])


class TestLinearSearch(unittest.TestCase):
    def check(self, cases):
        for name in LINEAR:
            for nums, target, want in cases:
                with self.subTest(func=name, nums=nums, target=target):
                    self.assertEqual(getattr(m, name)(nums, target), want)

    def test_found(self):
        self.check([
            ([4, 2, 7, 2], 7, 2),
            ([4, 2, 7, 2], 4, 0),
            ([4, 2, 7, 9], 9, 3),
            (["a", "b", "c"], "b", 1),
        ])

    def test_first_of_duplicates(self):
        self.check([([4, 2, 7, 2], 2, 1), ([5, 5, 5], 5, 0)])

    def test_not_found(self):
        self.check([([4, 2, 7, 2], 5, -1), ([1], 2, -1)])

    def test_empty_and_single(self):
        self.check([([], 1, -1), ([3], 3, 0)])


if __name__ == "__main__":
    unittest.main()
