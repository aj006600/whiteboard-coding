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

講義：02-patterns.md
自我檢查：python3 scripts/check.py ch02_09
"""


def pascal_rows(n):
    """解法一：由上一行推出下一行"""


def pascal_rows_comb(n):
    """用內建：每個位置直接用組合數 C(i, j) 算"""


def print_pascal(n):
    """印出置中的三角形：空格用字串乘法，數字用 join"""
