"""5.8 字串壓縮【加分】

把連續重複的字元寫成「字元 + 連續的個數」。

範例：
    s = "aaabb" → "a3b2"
    s = "aabcccccaaa" → "a2b1c5a3"
    s = "abc" → "a1b1c1"
    s = "a" → "a1"
    s = "" → ""

講義：05-strings.md
自我檢查：python3 scripts/check.py ch05_08
"""


def compress_concat(s):
    """解法一：跟目前這一段的字元比，換字元時把上一段接上去"""


def compress_list(s):
    """解法二：i 指著一段的開頭，j 往右找到這段的結尾；每段放進 list，最後 join"""
