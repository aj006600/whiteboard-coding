"""5.7 反轉句子裡的單字順序【常考】

把句子裡的單字順序反過來（單字本身不反轉）。
單字之間可能有好幾個空白，前後也可能有空白；
回傳的句子單字之間只留一個空白，前後不留空白。

範例：
    s = "the sky is blue" → "blue is sky the"
    s = "  hello world  " → "world hello"
    s = "a good   example" → "example good a"
    s = "" → ""

講義：05-strings.md
自我檢查：python3 scripts/check.py ch05_07
"""


def reverse_words_builtin(s):
    """用內建：split() 切出單字，反轉後用一個空白接回去"""


def reverse_words_manual(s):
    """解法一：不用 split，自己掃字元切出單字，再從最後一個單字往前放"""
