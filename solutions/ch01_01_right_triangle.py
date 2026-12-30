"""1.1 直角三角形【必考】

印出 n 行的直角三角形：第 i 行印 i 個星號。

範例：n = 4
*
**
***
****

n = 0 時什麼都不印。

變化題（同一個檔案）：
    inverted_triangle_mul：倒直角三角形，第 1 行 n 個星號，每行少一個
    right_aligned_mul：靠右對齊，第 i 行先印 n - i 個空格，再印 i 個星號
    number_triangle_accumulate：數字三角形，第 i 行印出 1 到 i（1、12、123）
"""


# 解法：字串乘法，一次印一整行
def right_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * i)


# 變化題 1：倒直角三角形，第 i 行 n - i + 1 個星號
def inverted_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * (n - i + 1))


# 變化題 2：靠右對齊，第 i 行 n - i 個空格 + i 個星號
def right_aligned_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)


# 變化題 3：數字三角形，每一行是上一行再接一個數字
def number_triangle_accumulate(n):
    row = ""
    for i in range(1, n + 1):
        row += str(i)
        print(row)
