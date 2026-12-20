"""7.1 線性搜尋【常考】

在 list nums 裡找 target，回傳它第一次出現的 index；找不到回傳 -1。

範例：
    nums = [4, 2, 7, 2], target = 2 → 1（有兩個 2，回傳第一個）
    nums = [4, 2, 7, 2], target = 5 → -1
    nums = [], target = 1 → -1
"""


# 用內建：index() 找不到會丟 ValueError，所以先用 in 檢查
def linear_search_builtin(nums, target):
    if target in nums:
        return nums.index(target)
    return -1


# 不用內建：從頭一個一個比
def linear_search_loop(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1
