"""6.8 找出現最多次的元素【常考】

回傳 list 裡出現最多次的元素；同樣多次時回傳最先出現的那個；空 list 回傳 None。

範例：
    nums = [1, 3, 2, 3, 1, 3] → 3
    nums = [2, 1, 1, 2] → 2（都出現 2 次，2 先出現）
    nums = [] → None
"""

from collections import Counter


# 用內建：Counter 計數，most_common(1) 拿第一名
def most_frequent_builtin(nums):
    if not nums:
        return None
    return Counter(nums).most_common(1)[0][0]


# 解法一：暴力，每個元素都數一次（count 是 O(n)）
def most_frequent_brute(nums):
    best = None
    best_count = 0
    for x in nums:
        c = nums.count(x)
        if c > best_count:
            best = x
            best_count = c
    return best


# 解法二：dict 計數走一次，再找次數最多的
def most_frequent_dict(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    best = None
    best_count = 0
    for x, c in counts.items():
        if c > best_count:
            best = x
            best_count = c
    return best
