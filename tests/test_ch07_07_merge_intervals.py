import unittest

from tests.support import load

m = load("ch07_07_merge_intervals")


class TestMergeIntervals(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
            ([[1, 4], [2, 3]], [[1, 4]]),
            ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
            ([[1, 10], [2, 3], [4, 5], [11, 12]], [[1, 10], [11, 12]]),
        ]
        for intervals, want in cases:
            with self.subTest(func="merge_intervals", intervals=intervals):
                self.assertEqual(m.merge_intervals(intervals), want)

    def test_touching(self):
        with self.subTest(func="merge_intervals"):
            self.assertEqual(m.merge_intervals([[1, 4], [4, 5]]), [[1, 5]])

    def test_unsorted_input(self):
        with self.subTest(func="merge_intervals"):
            self.assertEqual(m.merge_intervals([[8, 10], [1, 3], [2, 6]]), [[1, 6], [8, 10]])

    def test_empty_and_one(self):
        with self.subTest(func="merge_intervals"):
            self.assertEqual(m.merge_intervals([]), [])
            self.assertEqual(m.merge_intervals([[5, 7]]), [[5, 7]])

    def test_input_not_changed(self):
        with self.subTest(func="merge_intervals"):
            intervals = [[2, 6], [1, 3]]
            m.merge_intervals(intervals)
            self.assertEqual(intervals, [[2, 6], [1, 3]])


if __name__ == "__main__":
    unittest.main()
