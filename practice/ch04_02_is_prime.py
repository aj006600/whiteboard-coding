"""4.2 判斷質數【常考】

判斷整數 n 是不是質數（只能被 1 和自己整除、而且大於 1 的整數）。

範例：
    n = 7 → True
    n = 9 → False
    n = 2 → True
    n = 1 → False（1 不是質數）
    n = 0、負數 → False

講義：04-numbers.md
自我檢查：python3 scripts/check.py ch04_02
"""


def is_prime_basic(n):
    """解法一：從 2 試到 n - 1"""


def is_prime_sqrt(n):
    """解法二：只試到根號 n（i * i <= n）"""
