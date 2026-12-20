"""7.6 合併排序與快速排序【加分】

不用 sorted() 和 list.sort()，回傳由小到大排好的新 list，不改到 nums。
平均時間要 O(n log n)。

範例：
    [38, 27, 43, 3, 9, 82, 10] → [3, 9, 10, 27, 38, 43, 82]
    [3, 3, 1] → [1, 3, 3]
    [] → []
"""


# 合併兩個排好的 list：6.5 的雙指標
def merge(a, b):
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


# 解法一：合併排序，切成兩半各自排好，再合併
def merge_sort(nums):
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    return merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))


# 解法二：快速排序，挑中間的數當基準值，分成小於、等於、大於三堆，左右兩堆再遞迴
def quick_sort(nums):
    if len(nums) <= 1:
        return nums[:]
    pivot = nums[len(nums) // 2]
    smaller = [x for x in nums if x < pivot]
    equal = [x for x in nums if x == pivot]
    larger = [x for x in nums if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)
