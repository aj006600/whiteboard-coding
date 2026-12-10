"""2.7 空心直角三角形【必考】

印出 n 行的空心直角三角形：只印出三條邊，裡面是空格。
第 1 行一個星號，最後一行 n 個星號，中間的行只有頭尾兩個星號。

範例：n = 5（· 代表空格）
*
**
*·*
*··*
*****

行尾不要有多餘的空格。n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈，每個位置判斷要印星號還是空格
def hollow_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()


# 解法二：字串乘法，分三種行
def hollow_triangle_mul(n):
    for i in range(1, n + 1):
        if i == 1:
            print("*")
        elif i == n:
            print("*" * n)
        else:
            print("*" + " " * (i - 2) + "*")
