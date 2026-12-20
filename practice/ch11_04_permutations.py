"""11.4 排列組合的遞迴：全排列【加分】

給一個沒有重複數字的 list，回傳所有排列（順序不同算不同）。

範例：
    [1, 2, 3] → [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    [1] → [[1]]
    [] → [[]]（什麼都不放，也算一種排法）

講義：11-bonus.md
自我檢查：python3 scripts/check.py ch11_04
"""


def permutations_builtin(nums):
    """用內建：itertools.permutations"""


def permutations_recursive(nums):
    """解法一：每次挑一個當第一個，剩下的遞迴排"""


def permutations_backtrack(nums):
    """解法二：回溯，path 一路往下放、回來時拿掉"""
