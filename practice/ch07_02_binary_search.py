"""7.2 二分搜尋【常考】

nums 已經由小到大排好，而且沒有重複的數字。找 target 的 index，找不到回傳 -1。

範例：
    nums = [1, 3, 5, 7, 9, 11], target = 7 → 3
    nums = [1, 3, 5, 7, 9, 11], target = 4 → -1
    nums = [], target = 1 → -1

講義：07-search-sort.md
自我檢查：python3 scripts/check.py ch07_02
"""


def binary_search_builtin(nums, target):
    """用內建：bisect_left 回傳 target 該插入的位置，還要確認那一格真的是 target"""


def binary_search_loop(nums, target):
    """解法一：迴圈，搜尋範圍是閉區間 [lo, hi]"""


def binary_search_recursive(nums, target, lo=0, hi=None):
    """解法二：遞迴，把搜尋範圍 lo、hi 當參數傳下去"""
