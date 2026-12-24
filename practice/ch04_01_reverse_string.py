"""4.1 反轉字串與陣列【常考】

1. 反轉字串：回傳把字串 s 前後反過來的新字串。
2. 反轉陣列：把 list nums 前後顛倒，不用內建、原地修改，不回傳。

範例：
    s = "hello" → "olleh"、"ab" → "ba"、"a" → "a"、"" → ""
    nums = [1, 2, 3, 4, 5] → [5, 4, 3, 2, 1]、[] → []

講義：04-strings.md
自我檢查：python3 scripts/check.py ch04_01
"""


def reverse_builtin(s):
    """用內建：切片的 step 是 -1，從尾巴走到頭"""


def reverse_loop(s):
    """解法一：從最後一個字元往前，一個一個接起來"""


def reverse_two_pointers(s):
    """解法二：轉成 list，左右兩端交換往中間走，最後 join 接回字串"""


def reverse_array_in_place(nums):
    """陣列，不用內建：原地修改，左右兩端交換往中間走"""
