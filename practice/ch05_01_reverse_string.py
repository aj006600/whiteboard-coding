"""5.1 反轉字串【常考】

回傳把字串 s 前後反過來的新字串。

範例：
    s = "hello" → "olleh"
    s = "ab" → "ba"
    s = "a" → "a"
    s = "" → ""

講義：05-strings.md
自我檢查：python3 scripts/check.py ch05_01
"""


def reverse_builtin(s):
    """用內建：切片的 step 是 -1，從尾巴走到頭"""


def reverse_loop(s):
    """解法一：從最後一個字元往前，一個一個接起來"""


def reverse_two_pointers(s):
    """解法二：轉成 list，左右兩端交換往中間走，最後 join 接回字串"""
