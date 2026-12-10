"""6.8 找出現最多次的元素【常考】

回傳 list 裡出現最多次的元素；同樣多次時回傳最先出現的那個；空 list 回傳 None。

範例：
    nums = [1, 3, 2, 3, 1, 3] → 3
    nums = [2, 1, 1, 2] → 2（都出現 2 次，2 先出現）
    nums = [] → None

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_08
"""


def most_frequent_builtin(nums):
    """用內建：Counter 計數，most_common(1) 拿第一名"""


def most_frequent_brute(nums):
    """解法一：暴力，每個元素都數一次（count 是 O(n)）"""


def most_frequent_dict(nums):
    """解法二：dict 計數走一次，再找次數最多的"""
