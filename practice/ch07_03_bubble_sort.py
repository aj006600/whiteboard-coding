"""7.3 氣泡排序【常考】

不用 sorted() 和 list.sort()，把 nums 由小到大排好。
原地修改 nums，並回傳同一個 list。

範例：
    [5, 1, 4, 2, 8] → [1, 2, 4, 5, 8]
    [3, 3, 1] → [1, 3, 3]
    [] → []

講義：07-search-sort.md
自我檢查：python3 scripts/check.py ch07_03
"""


def bubble_sort_basic(nums):
    """解法一：每一輪從頭比相鄰兩個，大的往後換；第 i 輪結束時最後 i + 1 個已經排好"""


def bubble_sort_early_exit(nums):
    """解法二：某一輪完全沒有交換，代表已經排好，提早結束"""
