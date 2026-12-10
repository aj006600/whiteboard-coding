"""4.3 列出 n 以內的質數【常考】

回傳 2 到 n（含 n）之間所有的質數，由小到大。

範例：
    n = 10 → [2, 3, 5, 7]
    n = 2 → [2]
    n = 1 → []

講義：04-numbers.md
自我檢查：python3 scripts/check.py ch04_03
"""


def is_prime(n):
    """輔助函式：判斷一個數是不是質數（同 4.2 解法二）"""


def primes_basic(n):
    """解法一：每個數字都判斷一次"""


def primes_sieve(n):
    """解法二：篩法，找到一個質數就把它的倍數全部劃掉"""
