"""3.6 次方【必考】

不用 ** 和 pow()，回傳 base 的 exp 次方。

範例：
    base = 2, exp = 10 → 1024
    base = 3, exp = 0 → 1
    base = -2, exp = 3 → -8

假設 exp 是 >= 0 的整數。

講義：03-recursion.md
自我檢查：python3 scripts/check.py ch03_06
"""


def power_builtin(base, exp):
    """用內建：面試官沒禁止時最簡單"""


def power_loop(base, exp):
    """解法一：迴圈乘 exp 次"""


def power_fast(base, exp):
    """解法二：快速冪，次方每次減半"""
