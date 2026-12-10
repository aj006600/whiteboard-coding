"""7.4 選擇排序【常考】

不用 sorted() 和 list.sort()，把 nums 由小到大排好。

範例：
    [64, 25, 12, 22, 11] → [11, 12, 22, 25, 64]
    [2, 1, 2] → [1, 2, 2]
    [] → []
"""


# 解法一（直覺）：每次從剩下的數字找出最小值，搬到新的 list；不改輸入
def selection_sort_new_list(nums):
    rest = nums[:]
    result = []
    while rest:
        smallest = rest[0]
        for x in rest:
            if x < smallest:
                smallest = x
        rest.remove(smallest)
        result.append(smallest)
    return result


# 解法二：原地交換，第 i 輪把剩下的最小值換到位置 i；回傳同一個 list
def selection_sort_in_place(nums):
    n = len(nums)
    for i in range(n - 1):
        min_i = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_i]:
                min_i = j
        nums[i], nums[min_i] = nums[min_i], nums[i]
    return nums
