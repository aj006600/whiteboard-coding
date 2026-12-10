"""6.4 兩數之和【常考】

找出 list 裡兩個「不同位置」的數字，加起來等於 target，回傳它們的索引 [i, j]（i < j）。
找不到回傳 None；有多組答案時回傳任一組都可以。

範例：
    nums = [2, 7, 11, 15], target = 9 → [0, 1]
    nums = [3, 2, 4], target = 6 → [1, 2]
    nums = [3, 3], target = 6 → [0, 1]
    nums = [1, 2], target = 7 → None

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_04
"""


def two_sum_brute(nums, target):
    """解法一：暴力，每一對都試"""


def two_sum_dict(nums, target):
    """解法二：dict 記住「看過的數字 → 索引」，查另一半在不在"""
