"""2.1 直角三角形【必考】

印出 n 行的直角三角形：第 i 行印 i 個星號。

範例：n = 4
*
**
***
****

n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈，一次印一個星號
def right_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        print()


# 解法二：字串乘法，一次印一整行
def right_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * i)
