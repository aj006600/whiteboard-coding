import unittest

from tests.support import load

m = load("ch02_06_coin_change")
FUNCS = ["coin_change_recursive", "coin_change_memo", "coin_change"]
FAST = ["coin_change_memo", "coin_change"]


class TestCoinChange(unittest.TestCase):
    def test_examples(self):
        cases = [
            ([1, 2, 5], 11, 3),
            ([1, 3, 4], 6, 2),
            ([2, 5], 6, 3),
            ([2], 3, -1),
            ([1], 0, 0),
            ([3, 7], 1, -1),
        ]
        for name in FUNCS:
            for coins, amount, want in cases:
                with self.subTest(func=name, coins=coins, amount=amount):
                    self.assertEqual(getattr(m, name)(coins, amount), want)

    def test_larger_amount(self):
        # 只測不會重複計算的寫法
        for name in FAST:
            for coins, amount, want in [([1, 2, 5], 100, 20), ([2], 101, -1), ([186, 419, 83, 408], 6249, 20)]:
                with self.subTest(func=name, coins=coins, amount=amount):
                    self.assertEqual(getattr(m, name)(coins, amount), want)

    def test_returns_int(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsInstance(getattr(m, name)([1, 2, 5], 11), int)


if __name__ == "__main__":
    unittest.main()
