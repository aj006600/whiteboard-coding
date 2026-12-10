"""6.5 合併兩個已排序的陣列【常考】

a 和 b 都已經由小到大排好，回傳合併後、一樣由小到大排好的新 list。

範例：
    a = [1, 3, 5], b = [2, 4, 6, 8] → [1, 2, 3, 4, 5, 6, 8]
    a = [], b = [1, 2] → [1, 2]

講義：06-arrays.md
自我檢查：python3 scripts/check.py ch06_05
"""


def merge_builtin(a, b):
    """用內建：接起來再排序"""


def merge_two_pointers(a, b):
    """解法一：雙指標，每次拿兩邊比較小的那個"""
