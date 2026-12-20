import copy
import unittest

from tests.support import load

m = load("ch06_02_rotate_matrix")

CASES = [
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
    ([[5]], [[5]]),
    (
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
        [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]],
    ),
]


class TestRotateCopy(unittest.TestCase):
    def test_returns_rotated(self):
        for matrix, want in CASES:
            with self.subTest(func="rotate_copy", n=len(matrix)):
                self.assertEqual(m.rotate_copy(copy.deepcopy(matrix)), want)

    def test_input_unchanged(self):
        with self.subTest(func="rotate_copy"):
            matrix = [[1, 2], [3, 4]]
            m.rotate_copy(matrix)
            self.assertEqual(matrix, [[1, 2], [3, 4]])

    def test_empty(self):
        with self.subTest(func="rotate_copy"):
            self.assertEqual(m.rotate_copy([]), [])


class TestRotateInPlace(unittest.TestCase):
    def test_mutates_and_returns_none(self):
        for matrix, want in CASES:
            with self.subTest(func="rotate", n=len(matrix)):
                work = copy.deepcopy(matrix)
                self.assertIsNone(m.rotate(work))
                self.assertEqual(work, want)

    def test_same_row_objects(self):
        # 原地：呼叫的人手上的每一列 list 都還是同一個物件
        with self.subTest(func="rotate"):
            work = [[1, 2], [3, 4]]
            first_row = work[0]
            m.rotate(work)
            self.assertIs(work[0], first_row)
            self.assertEqual(work, [[3, 1], [4, 2]])

    def test_four_times_is_identity(self):
        with self.subTest(func="rotate"):
            work = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
            for _ in range(4):
                m.rotate(work)
            self.assertEqual(work, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])


if __name__ == "__main__":
    unittest.main()
