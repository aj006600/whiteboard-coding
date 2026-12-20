"""6.5 插入排序【常考】

不用 sorted() 和 list.sort()，把 nums 由小到大排好。
原地修改 nums，並回傳同一個 list。

範例：
    [5, 2, 4, 6, 1, 3] → [1, 2, 3, 4, 5, 6]
    [3, 3, 1] → [1, 3, 3]
    [] → []

講義：06-search-sort.md
自我檢查：python3 scripts/check.py ch06_05
"""


def insertion_sort_swap(nums):
    """解法一（直覺）：nums[i] 比左邊的鄰居小，就交換，一路往左換到不能換為止"""


def insertion_sort_shift(nums):
    """解法二：先把 nums[i] 拿起來，比它大的往右挪一格，最後放進空出來的位置"""
