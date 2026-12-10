"""2.3 靠右對齊的直角三角形【必考】

印出 n 行、靠右對齊的直角三角形：第 i 行先印 n - i 個空格，再印 i 個星號。

範例：n = 4（· 代表空格）
···*
··**
·***
****

行尾不要有多餘的空格。n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈，先印空格再印星號
def right_aligned_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(i):
            print("*", end="")
        print()


# 解法二：字串乘法
def right_aligned_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)
