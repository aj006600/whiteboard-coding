"""6.10 最大連續子陣列和【加分】

找出「連續的一段」（至少一個元素），讓這段的總和最大，回傳這個總和。

範例：
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4] → 6（[4, -1, 2, 1]）
    nums = [5, 4, -1, 7, 8] → 23（整段）
    nums = [-3, -1, -2] → -1（全負數時取最大的那一個）

假設 nums 至少有一個元素。
"""


# 解法一：暴力，每個起點往右加，記住最大
def max_subarray_brute(nums):
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


# 解法二：Kadane，前面的和是負的就丟掉，從自己重新開始
def max_subarray_kadane(nums):
    best = nums[0]
    current = 0
    for x in nums:
        current = max(x, current + x)
        best = max(best, current)
    return best
