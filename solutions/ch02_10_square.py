"""2.10 正方形與空心正方形【必考】

square：印出 n × n 的實心正方形。
hollow_square：只印外框，第一行和最後一行全是星號，中間的行只有頭尾兩個星號。

範例：n = 4（· 代表空格）
square        hollow_square
****          ****
****          *··*
****          *··*
****          ****

n = 1 時兩種都是一個星號；n = 0 時什麼都不印。
"""


# 實心，解法一：巢狀迴圈
def square_loop(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print("*", end="")
        print()


# 實心，解法二：字串乘法
def square_mul(n):
    for i in range(1, n + 1):
        print("*" * n)


# 空心，解法一：巢狀迴圈，在邊上就印星號
def hollow_square_loop(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == 1 or i == n or j == 1 or j == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()


# 空心，解法二：字串乘法，第一行和最後一行全滿
def hollow_square_mul(n):
    for i in range(1, n + 1):
        if i == 1 or i == n:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")
