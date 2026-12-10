import unittest

from tests.support import load

m = load("ch09_03_permutations")
FUNCS = ["permutations_builtin", "permutations_recursive", "permutations_backtrack"]


class TestPermutations(unittest.TestCase):
    def test_three_numbers(self):
        want = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(sorted(getattr(m, name)([1, 2, 3])), want)

    def test_count_is_factorial(self):
        for name in FUNCS:
            with self.subTest(func=name):
                result = getattr(m, name)([1, 2, 3, 4, 5])
                self.assertEqual(len(result), 120)
                self.assertEqual(len({tuple(p) for p in result}), 120)

    def test_edges(self):
        for name in FUNCS:
            for nums, want in [([], [[]]), ([7], [[7]]), ([1, 2], [[1, 2], [2, 1]])]:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(sorted(getattr(m, name)(nums)), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            nums = [1, 2, 3]
            getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertEqual(nums, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
