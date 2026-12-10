"""2.2 倒直角三角形【必考】

印出 n 行的倒直角三角形：第 1 行 n 個星號，每行少一個。

範例：n = 4
****
***
**
*

n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈
def inverted_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i + 1):
            print("*", end="")
        print()


# 解法二：字串乘法
def inverted_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * (n - i + 1))
