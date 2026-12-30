"""7.1 二分搜尋【常考】

nums 已經由小到大排好，而且沒有重複的數字。找 target 的 index，找不到回傳 -1。

範例：
    nums = [1, 3, 5, 7, 9, 11], target = 7 → 3
    nums = [1, 3, 5, 7, 9, 11], target = 4 → -1
    nums = [], target = 1 → -1
"""


# 解法二：二分搜尋，搜尋範圍是閉區間 [lo, hi]
def binary_search_loop(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# 解法一：從頭一個一個比（線性搜尋），沒排序也能用
def linear_search_loop(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1
