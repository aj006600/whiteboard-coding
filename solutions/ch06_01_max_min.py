"""6.1 找最大值和最小值【常考】

回傳 list 裡的最大值和最小值 (最大, 最小)；空 list 回傳 None。

範例：
    nums = [3, 7, 1, 9, 4] → (9, 1)
    nums = [-5] → (-5, -5)
    nums = [] → None
"""


# 用內建：max 和 min
def max_min_builtin(nums):
    if not nums:
        return None
    return max(nums), min(nums)


# 解法一：不用內建，走一次同時記住最大和最小
def max_min_loop(nums):
    if not nums:
        return None
    biggest = nums[0]
    smallest = nums[0]
    for x in nums[1:]:
        if x > biggest:
            biggest = x
        if x < smallest:
            smallest = x
    return biggest, smallest
