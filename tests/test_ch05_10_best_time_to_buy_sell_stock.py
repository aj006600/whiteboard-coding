import unittest

from tests.support import load

m = load("ch05_10_best_time_to_buy_sell_stock")
FUNCS = ["max_profit_brute", "max_profit"]


class TestMaxProfit(unittest.TestCase):
    def test_profit(self):
        cases = [([7, 1, 5, 3, 6, 4], 5), ([1, 2], 1), ([2, 4, 1, 7], 6), ([3, 3, 5, 0, 0, 3, 1, 4], 4)]
        for name in FUNCS:
            for prices, want in cases:
                with self.subTest(func=name, prices=prices):
                    self.assertEqual(getattr(m, name)(prices), want)

    def test_no_profit(self):
        # 一路跌、價格都一樣：不買，回傳 0
        for name in FUNCS:
            for prices in ([7, 6, 4, 3, 1], [5, 5, 5], [2, 1]):
                with self.subTest(func=name, prices=prices):
                    self.assertEqual(getattr(m, name)(prices), 0)

    def test_must_buy_before_sell(self):
        # 最高價在最低價前面，不能用最高減最低
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([9, 1, 2]), 1)

    def test_empty_and_one(self):
        for name in FUNCS:
            for prices in ([], [5]):
                with self.subTest(func=name, prices=prices):
                    self.assertEqual(getattr(m, name)(prices), 0)


if __name__ == "__main__":
    unittest.main()
