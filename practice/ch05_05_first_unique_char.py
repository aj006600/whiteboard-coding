"""5.5 找第一個不重複的字元【常考】

回傳 s 裡第一個只出現一次的字元；全部都有重複（或 s 是空字串）就回傳 None。

範例：
    s = "leetcode" → "l"
    s = "loveleetcode" → "v"
    s = "swiss" → "w"
    s = "aabb" → None
    s = "" → None

講義：05-strings.md
自我檢查：python3 scripts/check.py ch05_05
"""


def first_unique_brute(s):
    """解法一：每個字元都去數一次它出現幾次"""


def first_unique_count(s):
    """解法二：先整串數一遍，再照原本的順序找第一個次數是 1 的"""
