"""1.2 置中金字塔【必考】

印出 n 行的金字塔：第 i 行先印 n - i 個空格，再印 2i - 1 個星號。

範例：n = 4（· 代表空格）
···*
··***
·*****
*******

行尾不要有多餘的空格。n = 0 時什麼都不印。

變化題（同一個檔案）：
    inverted_pyramid_mul：倒金字塔，第 i 行 i - 1 個空格 + 2(n - i) + 1 個星號
    diamond_mul：菱形，金字塔接上少一行的倒金字塔，共 2n - 1 行

講義：01-patterns.md
自我檢查：python3 scripts/check.py ch01_02
"""


def pyramid_loop(n):
    """解法一：巢狀迴圈"""


def pyramid_mul(n):
    """解法二：字串乘法"""


def inverted_pyramid_mul(n):
    """變化題：倒金字塔，第 i 行 i - 1 個空格 + 2(n - i) + 1 個星號"""


def diamond_mul(n):
    """變化題：菱形，上半部是金字塔，下半部是少一行的倒金字塔"""
