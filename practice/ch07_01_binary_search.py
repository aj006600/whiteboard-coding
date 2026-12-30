"""7.1 二分搜尋【常考】

nums 已經由小到大排好，而且沒有重複的數字。找 target 的 index，找不到回傳 -1。

範例：
    nums = [1, 3, 5, 7, 9, 11], target = 7 → 3
    nums = [1, 3, 5, 7, 9, 11], target = 4 → -1
    nums = [], target = 1 → -1

講義：07-search-sort.md
自我檢查：python3 scripts/check.py ch07_01
"""


def binary_search_loop(nums, target):
    """解法二：二分搜尋，搜尋範圍是閉區間 [lo, hi]"""


def linear_search_loop(nums, target):
    """解法一：從頭一個一個比（線性搜尋），沒排序也能用"""
