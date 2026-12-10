"""2.6 菱形【必考】

n 是上半部（含中間最寬那行）的行數，總共印 2n - 1 行。
上半部是 n 行的金字塔，下半部是少一行的倒金字塔。

範例：n = 3（· 代表空格）
··*
·***
*****
·***
··*

行尾不要有多餘的空格。n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈，上下兩半分開印
def diamond_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()
    for i in range(n - 1, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()


# 解法二：字串乘法，上下兩半分開印
def diamond_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))
