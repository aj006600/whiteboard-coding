"""5.8 找出現最多次的元素【常考】

回傳 list 裡出現最多次的元素；同樣多次時回傳最先出現的那個；空 list 回傳 None。

範例：
    nums = [1, 3, 2, 3, 1, 3] → 3
    nums = [2, 1, 1, 2] → 2（都出現 2 次，2 先出現）
    nums = [] → None
"""


# 解法：dict 計數走一次，再找次數最多的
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
