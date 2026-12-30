"""7.2 氣泡排序【常考】

不用 sorted() 和 list.sort()，把 nums 由小到大排好。
原地修改 nums，並回傳同一個 list。

範例：
    [5, 1, 4, 2, 8] → [1, 2, 4, 5, 8]
    [3, 3, 1] → [1, 3, 3]
    [] → []
"""


# 解法：某一輪完全沒有交換，代表已經排好，提早結束
def bubble_sort_early_exit(nums):
    n = len(nums)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums
