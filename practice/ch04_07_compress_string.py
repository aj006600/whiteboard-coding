"""4.7 字串壓縮【加分】

把連續重複的字元寫成「字元 + 連續的個數」。

範例：
    s = "aaabb" → "a3b2"
    s = "aabcccccaaa" → "a2b1c5a3"
    s = "abc" → "a1b1c1"
    s = "a" → "a1"
    s = "" → ""

講義：04-strings.md
自我檢查：python3 scripts/check.py ch04_07
"""


def compress_concat(s):
    """解法：跟目前這一段的字元比，換字元時把上一段接上去"""
