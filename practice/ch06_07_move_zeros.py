"""6.7 把零移到最後【常考】

把 list 裡的 0 都移到最後，其他數字保持原本的先後順序。

範例：
    nums = [0, 1, 0, 3, 12] → [1, 3, 12, 0, 0]
    nums = [0, 0] → [0, 0]

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_07
"""


def move_zeros_new_list(nums):
    """解法一：建新 list，先放非零，再補零"""


def move_zeros_in_place(nums):
    """解法二：原地修改，雙指標（slow 是下一個非零要放的位置）"""
