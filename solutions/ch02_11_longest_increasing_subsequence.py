"""2.11 最長遞增子序列【加分】

回傳 nums 裡最長的嚴格遞增子序列有多長。
子序列可以跳著選，但要維持原本的先後順序。（LeetCode 300）

範例：
    [10, 9, 2, 5, 3, 7, 101, 18] → 4（例如 2, 3, 7, 18）
    [0, 1, 0, 3, 2, 3] → 4（0, 1, 2, 3）
    [7, 7, 7, 7] → 1（相等不算遞增）
    [] → 0
"""

from bisect import bisect_left


# 解法一：dp[i] = 以 nums[i] 結尾的最長遞增子序列長度，O(n²)
def lis_dp(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


# 解法二：tails[k] = 長度 k + 1 的遞增子序列最小的結尾，用二分搜尋更新，O(n log n)
def lis_bisect(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
