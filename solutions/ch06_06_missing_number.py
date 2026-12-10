"""6.6 找出缺少的數字【常考】

nums 裡有 1 到 n 中的 n - 1 個數字，每個最多一次、順序不定，剛好少了一個。回傳少掉的那個。

範例：
    nums = [3, 1, 5, 2] → 4（n = 5）
    nums = [2, 3] → 1（n = 3）
    nums = [] → 1（n = 1）
"""


# 解法一：放進 set，從 1 數到 n 看誰不在
def missing_set(nums):
    n = len(nums) + 1
    seen = set(nums)
    for x in range(1, n + 1):
        if x not in seen:
            return x


# 解法二：1 到 n 的總和減掉實際的總和
def missing_sum(nums):
    n = len(nums) + 1
    return n * (n + 1) // 2 - sum(nums)
