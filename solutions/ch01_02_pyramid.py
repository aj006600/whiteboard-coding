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
"""


# 解法一：巢狀迴圈
def pyramid_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()


# 解法二：字串乘法
def pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))


# 變化題：倒金字塔，第 i 行 i - 1 個空格 + 2(n - i) + 1 個星號
def inverted_pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (2 * (n - i) + 1))
