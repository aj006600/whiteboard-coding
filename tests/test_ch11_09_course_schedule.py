import unittest

from tests.support import load

m = load("ch11_09_course_schedule")
FUNCS = ["can_finish", "can_finish_dfs"]


class TestCanFinish(unittest.TestCase):
    def test_possible(self):
        cases = [
            (2, [[1, 0]]),
            (3, []),
            (4, [[1, 0], [2, 1], [3, 2]]),
            (4, [[1, 0], [2, 0], [3, 1], [3, 2]]),  # 菱形：3 有兩條路走到，但沒有環
            (5, [[1, 0], [4, 3]]),                  # 兩群互不相干
            (3, [[1, 0], [1, 0]]),                  # 重複的先修關係
        ]
        for name in FUNCS:
            for n, pre in cases:
                with self.subTest(func=name, n=n, pre=pre):
                    self.assertIs(getattr(m, name)(n, pre), True)

    def test_cycle(self):
        cases = [
            (2, [[1, 0], [0, 1]]),
            (3, [[1, 0], [2, 1], [0, 2]]),
            (4, [[1, 0], [2, 1], [3, 2], [1, 3]]),  # 0 沒問題，1 → 2 → 3 → 1 有環
            (1, [[0, 0]]),                          # 自己是自己的先修
        ]
        for name in FUNCS:
            for n, pre in cases:
                with self.subTest(func=name, n=n, pre=pre):
                    self.assertIs(getattr(m, name)(n, pre), False)

    def test_no_courses(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIs(getattr(m, name)(0, []), True)


if __name__ == "__main__":
    unittest.main()
