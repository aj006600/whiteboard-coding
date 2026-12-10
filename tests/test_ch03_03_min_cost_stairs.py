import unittest

from tests.support import load

m = load("ch03_03_min_cost_stairs")
FUNCS = ["min_cost_list", "min_cost_two_vars"]


class TestMinCostStairs(unittest.TestCase):
    def test_examples(self):
        cases = [
            ([10, 15, 20], 15),
            ([1, 100, 1, 1, 1, 100, 1, 1, 100, 1], 6),
        ]
        for name in FUNCS:
            for cost, want in cases:
                with self.subTest(func=name, cost=cost):
                    self.assertEqual(getattr(m, name)(cost), want)

    def test_two_steps(self):
        # 只有兩階：直接從比較便宜的那一階開始，一步跨到頂
        for name in FUNCS:
            for cost, want in [([5, 3], 3), ([0, 0], 0)]:
                with self.subTest(func=name, cost=cost):
                    self.assertEqual(getattr(m, name)(cost), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            cost = [10, 15, 20]
            getattr(m, name)(cost)
            with self.subTest(func=name):
                self.assertEqual(cost, [10, 15, 20])


if __name__ == "__main__":
    unittest.main()
