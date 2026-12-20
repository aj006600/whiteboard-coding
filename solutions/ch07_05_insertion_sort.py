"""7.5 插入排序【常考】

不用 sorted() 和 list.sort()，把 nums 由小到大排好。
原地修改 nums，並回傳同一個 list。

範例：
    [5, 2, 4, 6, 1, 3] → [1, 2, 3, 4, 5, 6]
    [3, 3, 1] → [1, 3, 3]
    [] → []
"""


# 解法一（直覺）：nums[i] 比左邊的鄰居小，就交換，一路往左換到不能換為止
def insertion_sort_swap(nums):
    for i in range(1, len(nums)):
        j = i
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j -= 1
    return nums


# 解法二：先把 nums[i] 拿起來，比它大的往右挪一格，最後放進空出來的位置
def insertion_sort_shift(nums):
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return nums
