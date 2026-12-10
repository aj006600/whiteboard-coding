"""2.9 巴斯卡三角形【常考】

pascal_rows(n) 回傳前 n 行（每行是一個 list）：
每行頭尾是 1，中間每個數字是上一行「左上 + 右上」。

print_pascal(n) 把前 n 行印成置中的三角形：
第 i 行先印 n - i 個空格，數字之間用一個空格隔開。

範例：pascal_rows(5)
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]

print_pascal(5)（· 代表空格）
····1
···1·1
··1·2·1
·1·3·3·1
1·4·6·4·1

print_pascal 假設 n <= 5（數字都是一位數才排得整齊）。n = 0 時回傳 []、什麼都不印。
"""

import math


# 解法一：由上一行推出下一行
def pascal_rows(n):
    rows = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows


# 用內建：每個位置直接用組合數 C(i, j) 算
def pascal_rows_comb(n):
    return [[math.comb(i, j) for j in range(i + 1)] for i in range(n)]


# 印出置中的三角形：空格用字串乘法，數字用 join
def print_pascal(n):
    rows = pascal_rows(n)
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(x) for x in rows[i - 1]))
