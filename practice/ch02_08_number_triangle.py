"""2.8 數字三角形【必考】

印出 n 行：第 i 行印出 1 到 i 的數字，中間不空格。

範例：n = 4
1
12
123
1234

假設 1 <= n <= 9（兩位數會讓形狀歪掉）；n = 0 時什麼都不印。

講義：02-patterns.md
自我檢查：python3 scripts/check.py ch02_08
"""


def number_triangle_loop(n):
    """解法一：巢狀迴圈，一次印一個數字"""


def number_triangle_accumulate(n):
    """解法二：一層迴圈，每行是上一行再接一個數字"""
