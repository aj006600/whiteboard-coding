import unittest

from tests.support import load

m = load("ch12_05_top_k")
KTH = ["kth_largest_sort", "kth_largest_heap"]


class TestKthLargest(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 2, 1, 5, 6, 4], 2, 5),
            ([3, 2, 1, 5, 6, 4], 1, 6),
            ([3, 2, 1, 5, 6, 4], 6, 1),
            ([-1, -5, 0, 3], 2, 0),
        ]
        for name in KTH:
            for nums, k, want in cases:
                with self.subTest(func=name, nums=nums, k=k):
                    self.assertEqual(getattr(m, name)(nums, k), want)

    def test_duplicates_count_separately(self):
        for name in KTH:
            for nums, k, want in (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4), ([5, 5, 5], 2, 5), ([1, 2, 2], 2, 2)):
                with self.subTest(func=name, nums=nums, k=k):
                    self.assertEqual(getattr(m, name)(nums, k), want)

    def test_single(self):
        for name in KTH:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([7], 1), 7)

    def test_input_not_changed(self):
        for name in KTH:
            with self.subTest(func=name):
                nums = [3, 1, 2]
                getattr(m, name)(nums, 2)
                self.assertEqual(nums, [3, 1, 2])


class TestTopK(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 2, 1, 5, 6, 4], 3, [6, 5, 4]),
            ([5, 5, 1], 2, [5, 5]),
            ([1, 2, 3], 3, [3, 2, 1]),
            ([4], 1, [4]),
        ]
        for nums, k, want in cases:
            with self.subTest(func="top_k_largest", nums=nums, k=k):
                self.assertEqual(m.top_k_largest(nums, k), want)


if __name__ == "__main__":
    unittest.main()
