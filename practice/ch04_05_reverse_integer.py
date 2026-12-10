"""4.5 反轉整數【常考】

把整數的位數倒過來，負數保留負號，反轉後開頭的 0 會消失。

範例：
    x = 123 → 321
    x = -123 → -321
    x = 120 → 21
    x = 0 → 0

講義：04-numbers.md
自我檢查：python3 scripts/check.py ch04_05
"""


def reverse_int_str(x):
    """用內建：轉成字串再反轉"""


def reverse_int_math(x):
    """不用內建：用 % 10 一位一位拿出來，接到答案後面"""
