"""6.6 合併排序與快速排序【加分】

不用 sorted() 和 list.sort()，回傳由小到大排好的新 list，不改到 nums。
平均時間要 O(n log n)。

範例：
    [38, 27, 43, 3, 9, 82, 10] → [3, 9, 10, 27, 38, 43, 82]
    [3, 3, 1] → [1, 3, 3]
    [] → []

講義：06-search-sort.md
自我檢查：python3 scripts/check.py ch06_06
"""


def merge(a, b):
    """合併兩個排好的 list：6.5 的雙指標"""


def merge_sort(nums):
    """解法一：合併排序，切成兩半各自排好，再合併"""


def quick_sort(nums):
    """解法二：快速排序，挑中間的數當基準值，分成小於、等於、大於三堆，左右兩堆再遞迴"""
