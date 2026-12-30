"""4.7 字串壓縮【加分】

把連續重複的字元寫成「字元 + 連續的個數」。

範例：
    s = "aaabb" → "a3b2"
    s = "aabcccccaaa" → "a2b1c5a3"
    s = "abc" → "a1b1c1"
    s = "a" → "a1"
    s = "" → ""
"""


# 解法：跟目前這一段的字元比，換字元時把上一段接上去
def compress_concat(s):
    if s == "":
        return ""
    result = ""
    current = s[0]
    count = 1
    for ch in s[1:]:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current = ch
            count = 1
    result += current + str(count)
    return result
