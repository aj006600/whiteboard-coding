"""6.1 找最大值和最小值【常考】

回傳 list 裡的最大值和最小值 (最大, 最小)；空 list 回傳 None。

範例：
    nums = [3, 7, 1, 9, 4] → (9, 1)
    nums = [-5] → (-5, -5)
    nums = [] → None

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_01
"""


def max_min_builtin(nums):
    """用內建：max 和 min"""


def max_min_loop(nums):
    """解法一：不用內建，走一次同時記住最大和最小"""
