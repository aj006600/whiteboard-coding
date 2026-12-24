"""3.6 1 到 n 的總和與奇偶數和【常考】

1. 回傳 1 + 2 + ... + n。
2. 回傳 (1 到 n 的奇數和, 1 到 n 的偶數和)。

範例：
    n = 10 → 總和 55，奇偶數和 (25, 30)
    n = 5 → 總和 15，奇偶數和 (9, 6)
    n = 0 → 總和 0，奇偶數和 (0, 0)

假設 n >= 0。

講義：03-numbers.md
自我檢查：python3 scripts/check.py ch03_06
"""


def sum_loop(n):
    """總和，解法一：迴圈，目前的總和從 0 開始，依序加上 1 到 n"""


def sum_recursive(n):
    """總和，解法二：遞迴，1 加到 n =（1 加到 n - 1）+ n"""


def sum_formula(n):
    """總和，解法三：公式 n × (n + 1) ÷ 2"""


def odd_even_sums_loop(n):
    """奇偶數和，解法一：迴圈，用 % 2 分成兩堆"""


def odd_even_sums_formula(n):
    """奇偶數和，解法二：公式，前 k 個奇數和是 k²、前 m 個偶數和是 m × (m + 1)"""
