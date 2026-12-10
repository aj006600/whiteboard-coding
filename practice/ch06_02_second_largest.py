"""6.2 找第二大的數【常考】

回傳 list 裡第二大的「不同的值」；不存在（空 list、只有一種值）回傳 None。

範例：
    nums = [3, 7, 1, 9, 4] → 7
    nums = [5, 5, 3] → 3
    nums = [5, 5] → None

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_02
"""


def second_largest_sort(nums):
    """解法一：去重複再排序"""


def second_largest_one_pass(nums):
    """解法二：走一次，記住最大和第二大"""
