import unittest

from tests.support import PrintCase, load, printed

m = load("ch02_11_multiplication_table")
FUNCS = ["multiplication_table_loop", "multiplication_table_join"]


class TestMultiplicationTable(PrintCase):
    def test_n_4(self):
        expected = (
            "1x1=1\n"
            "1x2=2 2x2=4\n"
            "1x3=3 2x3=6 3x3=9\n"
            "1x4=4 2x4=8 3x4=12 4x4=16\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_default_is_nine_rows(self):
        for name in FUNCS:
            with self.subTest(func=name):
                lines = printed(getattr(m, name)).split("\n")
                self.assertEqual(len(lines), 10)  # 9 行 + 最後換行後的空字串
                self.assertEqual(lines[8], "1x9=9 2x9=18 3x9=27 4x9=36 5x9=45 6x9=54 7x9=63 8x9=72 9x9=81")

    def test_edges(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (1,), "1x1=1\n")
                self.assertPrints(getattr(m, name), (0,), "")


if __name__ == "__main__":
    unittest.main()
