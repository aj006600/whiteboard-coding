"""6.9 反轉陣列【常考】

把 list 前後顛倒。

範例：
    nums = [1, 2, 3, 4, 5] → [5, 4, 3, 2, 1]
    nums = [] → []
"""


# 用內建：切片產生一個反過來的新 list
def reverse_array_builtin(nums):
    return nums[::-1]


# 解法一：不用內建，原地修改，左右兩端交換往中間走
def reverse_array_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
